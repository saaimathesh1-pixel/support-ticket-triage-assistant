
import streamlit as st
import pandas as pd
import json
from groq import Groq


# Connect to Groq
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)


# AI ticket analysis function
def analyse_ticket(ticket):

    with open(
        "prompts/triage_prompt.txt",
        "r",
        encoding="utf-8"
    ) as file:
        prompt = file.read()

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": prompt},
            {
                "role": "user",
                "content": json.dumps(ticket)
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


# Parse AI response
def parse_ai_response(ai_response):

    result = json.loads(ai_response)

    required_keys = [
        "category",
        "priority",
        "justification",
        "reply"
    ]

    for key in required_keys:
        if key not in result:
            raise ValueError(f"Missing field: {key}")

    allowed_categories = [
        "Billing",
        "Technical",
        "Account",
        "Feature Request",
        "Other"
    ]

    allowed_priorities = ["P1", "P2", "P3", "P4"]

    if result["category"] not in allowed_categories:
        raise ValueError("Invalid category")

    if result["priority"] not in allowed_priorities:
        raise ValueError("Invalid priority")

    if len(result["reply"].split()) > 100:
        raise ValueError("Reply must not exceed 100 words")

    return result


# Streamlit page settings
st.set_page_config(
    page_title="Support Ticket Triage Assistant",
    page_icon="🎫",
    layout="wide"
)

st.title("🎫 Support Ticket Triage Assistant")

st.write(
    "An AI-powered tool to categorize support tickets, "
    "assign priorities, and generate helpful customer replies."
)


# CSV upload
st.header("📂 Upload Support Tickets")

uploaded_file = st.file_uploader(
    "Choose your support ticket CSV file",
    type=["csv"]
)


if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        if df.empty:
            st.error("The uploaded CSV file is empty.")

        else:
            st.success("CSV file uploaded successfully!")

            st.subheader("📋 Uploaded Ticket Data")
            st.dataframe(df)

            required_columns = [
                "ticket_id",
                "customer_tier",
                "channel",
                "subject",
                "description",
                "created_at"
            ]

            if all(col in df.columns for col in required_columns):

                st.success("All required columns are available!")

                # Ticket statistics
                st.subheader("📊 Ticket Statistics")

                channel_counts = df["channel"].value_counts()

                st.write("Tickets by Channel")
                st.dataframe(channel_counts)

                tier_counts = df["customer_tier"].value_counts()

                st.write("Tickets by Customer Tier")
                st.dataframe(tier_counts)

                st.divider()

                # AI analysis
                st.subheader("🤖 AI Ticket Analysis")

                analyse_button = st.button(
                    "Analyse Tickets with AI"
                )

                if analyse_button:

                    results = []

                    progress_bar = st.progress(0)

                    for index, row in df.iterrows():

                        ticket = {
                            "ticket_id": row["ticket_id"],
                            "customer_tier": row["customer_tier"],
                            "channel": row["channel"],
                            "subject": row["subject"],
                            "description": row["description"]
                        }

                        try:
                            ai_response = analyse_ticket(ticket)

                            result = parse_ai_response(ai_response)

                            results.append({
                                **ticket,
                                **result
                            })

                        except Exception as e:

                            results.append({
                                **ticket,
                                "category": "Error",
                                "priority": "Error",
                                "justification": str(e),
                                "reply": "AI analysis failed."
                            })

                        progress_bar.progress(
                            (index + 1) / len(df)
                        )

                    # Save AI results
                    triaged_df = pd.DataFrame(results)

                    # Enterprise P1 tickets first
                    triaged_df["_enterprise_p1"] = (
                        (triaged_df["customer_tier"] == "Enterprise") &
                        (triaged_df["priority"] == "P1")
                    )

                    # Sort by priority
                    triaged_df["_priority_order"] = (
                        triaged_df["priority"].map({
                            "P1": 1,
                            "P2": 2,
                            "P3": 3,
                            "P4": 4
                        }).fillna(5)
                    )

                    triaged_df = triaged_df.sort_values(
                        by=["_enterprise_p1", "_priority_order"],
                        ascending=[False, True]
                    )

                    # Remove temporary columns
                    triaged_df = triaged_df.drop(
                        columns=[
                            "_enterprise_p1",
                            "_priority_order"
                        ]
                    )

                    st.session_state["triaged_tickets"] = triaged_df

                    st.success("Ticket analysis completed!")

                # Display results
                if "triaged_tickets" in st.session_state:

                    st.subheader("📋 AI Analysis Results")

                    selected_priority = st.selectbox(
                        "Filter tickets by priority",
                        ["All", "P1", "P2", "P3", "P4"]
                    )

                    triaged_df = st.session_state["triaged_tickets"]

                    if selected_priority == "All":

                        filtered_df = triaged_df

                    else:

                        filtered_df = triaged_df[
                            triaged_df["priority"] == selected_priority
                        ]

                    st.dataframe(
                        filtered_df,
                        use_container_width=True
                    )

                    # Download results
                    csv_data = triaged_df.to_csv(
                        index=False
                    ).encode("utf-8")

                    st.download_button(
                        label="⬇️ Download Triaged Tickets",
                        data=csv_data,
                        file_name="triaged_tickets.csv",
                        mime="text/csv"
                    )

            else:

                st.error(
                    "Invalid CSV! Please upload a file "
                    "with all six required columns."
                )

    except Exception as e:

        st.error(f"Unable to read the CSV file: {e}")

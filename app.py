import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

from src.logger import get_logger
from src.analytics import calculate_financial_summary
from src.analytics import monthly_summary
from src.analytics import category_expense_summary
from src.analytics import monthly_savings_trend
from src.analytics import payment_method_summary
from src.analytics import expense_extremes
from src.analytics import category_spending_percentage
from src.visualizations import expense_heatmap
from src.transaction_manager import load_transactions, add_transaction, update_transaction, delete_transaction
from src.budget_manager import load_budgets, save_budgets, update_budget, calculate_category_spending, calculate_budget_status
from src.report_generator import create_pdf_report

# Page Configuration
st.set_page_config(
    page_title="FinSight | Finance Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== LOGGING INITIALIZATION =====

logger = get_logger()

# Log application startup only once per session

if "finsight_startup_logged" not in st.session_state:

    logger.info("FinSight application started")

    st.session_state.finsight_startup_logged = True


# Load Custom CSS
def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


load_css()

# ===== PLOTLY CHART THEME =====

def apply_chart_theme(fig):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B0F14",
        plot_bgcolor="#141A23",
        font=dict(
            family="Inter, sans-serif",
            color="#F1F5F9",
            size=13
        ),
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(
            font=dict(color="#CBD5E1")
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#343A43"
    )

    fig.update_yaxes(
        gridcolor="#303640",
        zerolinecolor="#343A43"
    )

    return fig


# ===== FINSIGHT HEADING COMPONENTS =====

def render_page_header(eyebrow, title, description, icon_svg=None):

    icon_html = ""

    if icon_svg:
        icon_html = f'<div class="page-icon">{icon_svg}</div>'

    st.markdown(
        f"""<div class="page-header">
<div class="page-eyebrow">{eyebrow}</div>
<div class="page-title-row">
{icon_html}
<h1 class="page-title">{title}</h1>
</div>
<p class="page-description">{description}</p>
</div>""",
        unsafe_allow_html=True
    )


def render_section_heading(title):

    st.markdown(
        f"""<div class="section-heading">
<h2 class="section-title">{title}</h2>
</div>""",
        unsafe_allow_html=True
    )


def render_subsection_heading(title):

    st.markdown(
        f'<h3 class="subsection-title">{title}</h3>',
        unsafe_allow_html=True
    )


# ===== CUSTOM ANALYTICS ICON =====

ANALYTICS_ICON = """
<svg viewBox="0 0 48 48" fill="none">
<path d="M9 37V11" stroke="#64748B" stroke-width="2" stroke-linecap="round"/>
<path d="M9 37H40" stroke="#64748B" stroke-width="2" stroke-linecap="round"/>
<rect x="14" y="24" width="6" height="13" rx="2" fill="#F97316"/>
<rect x="24" y="17" width="6" height="20" rx="2" fill="#FB923C"/>
<rect x="34" y="10" width="6" height="27" rx="2" fill="#A78BFA"/>
<path d="M13 20L23 13L29 15L39 6" stroke="#FDBA74" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""


# Sidebar
with st.sidebar:

    st.markdown(
        """<div class="sidebar-brand">
            <svg viewBox="0 0 48 48" class="brand-icon">
            <rect x="2" y="2" width="44" height="44" rx="13" fill="#20242B" stroke="#3B414B" stroke-width="1.5"/>
            <path d="M15 34V14H32M15 23H27" fill="none" stroke="#F97316" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M19 30L24 25L28 28L36 18" fill="none" stroke="#FDBA74" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <div class="brand-name">
            <span class="brand-fin">Fin</span><span class="brand-sight">Sight</span>
            </div>
            </div>""",
            unsafe_allow_html=True
        )

    st.caption("PERSONAL FINANCE MANAGER")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "Analytics", "Transactions", "Budgets"],
        label_visibility="visible"
    )

    st.divider()

    st.caption("FinSight v1.0")


if page == "Dashboard":

    # Dashboard Header
    render_page_header(
        eyebrow="YOUR FINANCIAL WORKSPACE",
        title="Financial Overview",
        description="Your personal financial snapshot, all in one place."
    )

    st.divider()

    # Financial Summary
    summary = calculate_financial_summary()

    render_section_heading("Your Financial Summary")

    # Dashboard Metric Grid

    st.markdown(
        f"""<div class="metrics-grid">
            <div class="metric-card">
            <div class="metric-title">TOTAL INCOME</div>
            <div class="metric-value">₹{summary['Total Income']:,.2f}</div>
            </div>
            <div class="metric-card">
            <div class="metric-title">TOTAL EXPENSES</div>
            <div class="metric-value">₹{summary['Total Expenses']:,.2f}</div>
            </div>
            <div class="metric-card">
            <div class="metric-title">TOTAL SAVINGS</div>
            <div class="metric-value">₹{summary['Total Savings']:,.2f}</div>
            </div>
            <div class="metric-card">
            <div class="metric-title">SAVINGS RATE</div>
            <div class="metric-value">{summary['Savings Rate']:.2f}%</div>
            </div>
            </div>""",
                    unsafe_allow_html=True
                )


    # Financial Charts

    st.divider()

    col1, col2 = st.columns(2)


    # Income vs Expenses
    with col1:

        render_subsection_heading("Income vs Expenses")

        monthly_data = monthly_summary()

        monthly_data = monthly_data.reset_index()

        monthly_data["Month"] = monthly_data["Month"].astype(str)

        fig1 = px.bar(
            monthly_data,
            x="Month",
            y=["Income", "Expense"],
            barmode="group",
            color_discrete_sequence=["#F97316", "#A78BFA"]
        )

        fig1.update_layout(
            legend_title_text="Transaction Type",
            xaxis_title="Month",
            yaxis_title="Amount"
        )

        apply_chart_theme(fig1)

        st.plotly_chart(fig1, use_container_width=True)


    # Category-wise Expenses
    with col2:

        render_subsection_heading("Expense Breakdown")

        category_data = category_expense_summary()

        fig2 = px.pie(
            values=category_data.values,
            names=category_data.index,
            hole=0.55,
            color_discrete_sequence=[
                "#F97316",
                "#A78BFA",
                "#FBBF24",
                "#FB7185",
                "#34D399",
                "#C084FC",
                "#E879F9"
            ]
        )

        fig2.update_traces(
            textinfo="percent",
            textposition="inside"
        )

        fig2.update_layout(
            legend_title_text="Categories"
        )

        apply_chart_theme(fig2)

        st.plotly_chart(fig2, use_container_width=True)


    # Recent Transactions

    st.divider()

    render_section_heading("Recent Transactions")

    df = load_transactions()

    if not df.empty:

        df["Date"] = pd.to_datetime(df["Date"])

        recent_transactions = df.sort_values(
            by="Date",
            ascending=False
        ).head(10)

        st.dataframe(
            recent_transactions,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Amount": st.column_config.NumberColumn(
                    "Amount (₹)",
                    format="₹%.2f"
                ),
                "Date": st.column_config.DateColumn(
                    "Date",
                    format="DD MMM YYYY"
                )
            }
        )

    else:
        st.info("No transactions available.")


elif page == "Analytics":

    # Analytics Page Header
    render_page_header(
        eyebrow="INSIGHTS & SPENDING",
        title="Financial Analytics",
        description="Discover your spending patterns, track financial trends, and understand where your money goes.",
        icon_svg=ANALYTICS_ICON
    )

    st.divider()

    # Analytics Filters
    df = load_transactions()

    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.strftime("%Y-%m")

    render_section_heading("Analytics Filters")

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_month = st.selectbox(
            "Select Month",
            ["All"] + sorted(df["Month"].unique().tolist())
        )

    with col2:
        selected_category = st.selectbox(
            "Select Category",
            ["All"] + sorted(df["Category"].unique().tolist())
        )

    with col3:
        selected_type = st.selectbox(
            "Transaction Type",
            ["All", "Income", "Expense"]
        )

    # Apply Filters
    filtered_df = df.copy()

    if selected_month != "All":
        filtered_df = filtered_df[filtered_df["Month"] == selected_month]

    if selected_category != "All":
        filtered_df = filtered_df[filtered_df["Category"] == selected_category]

    if selected_type != "All":
        filtered_df = filtered_df[filtered_df["Type"] == selected_type]

    # Filtered Financial Summary
    summary = calculate_financial_summary(filtered_df)

    st.divider()

    # Analytics Summary Cards

    render_section_heading("Financial Summary")

    st.markdown(
        f"""<div class="metrics-grid">
            <div class="metric-card">
            <div class="metric-title">TOTAL INCOME</div>
            <div class="metric-value">₹{summary['Total Income']:,.2f}</div>
            </div>
            <div class="metric-card">
            <div class="metric-title">TOTAL EXPENSES</div>
            <div class="metric-value">₹{summary['Total Expenses']:,.2f}</div>
            </div>
            <div class="metric-card">
            <div class="metric-title">NET SAVINGS</div>
            <div class="metric-value">₹{summary['Total Savings']:,.2f}</div>
            </div>
            <div class="metric-card">
            <div class="metric-title">SAVINGS RATE</div>
            <div class="metric-value">{summary['Savings Rate']:.2f}%</div>
            </div>
            </div>""",
                unsafe_allow_html=True
    )


    st.divider()
    render_section_heading("Spending & Trend Analysis")

    st.write(
        "Visualise your monthly financial trends and understand "
        "how your spending is distributed."
    )

    col1, col2 = st.columns(2)

    # Monthly Financial Trend

    with col1:

        savings_data = monthly_savings_trend(filtered_df)

        if selected_type == "Income":

            chart_title = "Monthly Income Trend"
            y_column = "Income"
            y_label = "Income"

        elif selected_type == "Expense":

            chart_title = "Monthly Expense Trend"
            y_column = "Expense"
            y_label = "Expense"

        else:

            chart_title = "Monthly Savings Trend"
            y_column = "Savings"
            y_label = "Savings"

        render_subsection_heading(chart_title)

        fig = px.line(
            savings_data,
            x="Month",
            y=y_column,
            markers=True,
            color_discrete_sequence=["#F97316"]
        )

        fig.update_traces(
            line=dict(width=3),
            marker=dict(size=8)
        )

        fig.update_layout(
            yaxis_title=y_label,
            xaxis_title="Month"
        )

        apply_chart_theme(fig)

        st.plotly_chart(fig, use_container_width=True)

    # Payment Method Analysis
    with col2:

        payment_data = payment_method_summary(filtered_df)

        render_subsection_heading("Payment Method Analysis")

        if payment_data.empty:
            st.info("No expense data available for the selected filters.")

        else:
            fig = px.pie(
                payment_data,
                names=payment_data.index,
                values="Amount",
                title="Expense Distribution by Payment Method",
                hole=0.5,
                color_discrete_sequence=[
                    "#F97316",
                    "#A78BFA",
                    "#FBBF24",
                    "#FB7185",
                    "#34D399"
                ]
            )

            fig.update_traces(
                textinfo="percent+label",
                textposition="inside"
            )

            apply_chart_theme(fig)

            st.plotly_chart(fig, use_container_width=True)

    
    st.divider()
    render_section_heading("Monthly Spending Patterns")

    st.write(
        "Explore how your expenses are distributed across "
        "different categories and months."
    )

    # Monthly Expense Heatmap
    render_subsection_heading("Monthly Category-wise Expense Heatmap")

    heatmap_fig = expense_heatmap(filtered_df)

    if heatmap_fig is None:
        st.info("No expense data available for the selected filters.")
    else:
        st.pyplot(heatmap_fig)
        plt.close(heatmap_fig)

    # Expense Insights
    st.divider()

    render_section_heading("Expense Insights")

    st.write(
        "Identify your largest and smallest transactions "
        "to better understand your spending."
    )

    highest_expense, lowest_expense = expense_extremes(filtered_df)

    if highest_expense is None:
        st.info("No expense transactions found for the selected filters.")

    else:
        col1, col2 = st.columns(2)

        with col1:
            with st.container(border=True):

                render_subsection_heading("Highest Expense")

                st.metric(
                    "Amount",
                    f"₹{highest_expense['Amount']:,.2f}"
                )

                st.write(f"**Category:** {highest_expense['Category']}")
                st.write(f"**Description:** {highest_expense['Description']}")

        with col2:
            with st.container(border=True):

                render_subsection_heading("Lowest Expense")

                st.metric(
                    "Amount",
                    f"₹{lowest_expense['Amount']:,.2f}"
                )

                st.write(f"**Category:** {lowest_expense['Category']}")
                st.write(f"**Description:** {lowest_expense['Description']}")


    st.divider()
    render_section_heading("Category Analysis")

    st.write(
        "Understand which categories contribute most "
        "to your overall expenses."
    )

    # Category-wise Spending Percentage
    category_percentage = category_spending_percentage(filtered_df)

    render_subsection_heading("Category-wise Spending Percentage")

    if category_percentage.empty:
        st.info("No expense data available for the selected filters.")

    else:
        fig = px.pie(
            names=category_percentage.index,
            values=category_percentage.values,
            title="Percentage of Total Expenses by Category",
            hole=0.5,
            color_discrete_sequence=[
                "#F97316",
                "#A78BFA",
                "#FBBF24",
                "#FB7185",
                "#34D399",
                "#C084FC",
                "#60A5FA",
                "#E879F9"
            ]
        )

        fig.update_traces(
            textinfo="label+percent",
            textposition="inside"
        )

        apply_chart_theme(fig)

        st.plotly_chart(fig, use_container_width=True)

    # PDF Financial Report
    st.divider()

    render_section_heading("Category Analysis")

    if st.button("Generate Financial Report", use_container_width=True):

        try:

            report_path = create_pdf_report(filtered_df)

            with open(report_path, "rb") as pdf_file:
                pdf_data = pdf_file.read()

            logger.info("Financial report generated successfully")

            st.download_button(
                label="📄 Download Financial Report",
                data=pdf_data,
                file_name="FinSight_Financial_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception:

            logger.exception("Financial report generation failed")

            st.error(
                "Unable to generate the financial report. "
                "Please check the application logs."
            )


elif page == "Transactions":

    # Transactions Page Header
    render_page_header(
        eyebrow="TRANSACTION CENTER",
        title="Transactions",
        description="Track, manage, and organise all your income and expenses."
    )

    df = load_transactions()

    render_section_heading("Search Transactions")

    search_query = st.text_input(
        "Search by Description or Transaction ID",
        placeholder="e.g. Coffee or TXN1001"
    )

    transaction_filter = st.selectbox(
        "Filter by Transaction Type",
        ["All", "Income", "Expense"]
    )

    category_filter = st.selectbox(
        "Filter by Category",
        ["All"] + sorted(df["Category"].dropna().unique().tolist())
    )

    payment_filter = st.selectbox(
        "Filter by Payment Method",
        ["All"] + sorted(df["Payment_Method"].dropna().unique().tolist())
    )

    filtered_df = df.copy()

    if search_query:
        filtered_df = filtered_df[
            filtered_df["Description"].str.contains(search_query, case=False, na=False) |
            filtered_df["Transaction_ID"].str.contains(search_query, case=False, na=False)
        ]

    if transaction_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Type"] == transaction_filter
        ]

    if category_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Category"] == category_filter
        ]

    if payment_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Payment_Method"] == payment_filter
        ]

    if not filtered_df.empty:
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    else:
        st.info("No matching transactions found.")

    
    # CSV Export
    st.divider()

    render_section_heading("Export Transactions")

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Transactions as CSV",
        data=csv_data,
        file_name="FinSight_Transactions.csv",
        mime="text/csv",
        use_container_width=True
    )

    # Excel Export
    from io import BytesIO

    excel_buffer = BytesIO()
    filtered_df.to_excel(excel_buffer, index=False, engine="openpyxl")

    st.download_button(
        label="📊 Download Transactions as Excel",
        data=excel_buffer.getvalue(),
        file_name="FinSight_Transactions.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )


    # Add New Transaction

    st.divider()

    render_section_heading("Add New Transaction")

    with st.form("transaction_form"):

        col1, col2 = st.columns(2)

        with col1:

            transaction_type = st.selectbox(
                "Transaction Type",
                ["Expense", "Income"]
            )

            description = st.text_input("Description")

            category = st.selectbox(
                "Category",
                [
                    "Food", "Transport", "Shopping",
                    "Entertainment", "Bills", "Health",
                    "Education", "Salary", "Freelance",
                    "Investment"
                ]
            )

        with col2:

            amount = st.number_input(
                "Amount (₹)",
                min_value=1.0,
                step=100.0
            )

            date = st.date_input("Transaction Date")

            payment_method = st.selectbox(
                "Payment Method",
                [
                    "UPI", "Cash", "Credit Card",
                    "Debit Card", "Net Banking"
                ]
            )

        submitted = st.form_submit_button(
            "Add Transaction",
            use_container_width=True
        )

        if submitted:

            if description.strip():

                add_transaction(
                    str(date),
                    description,
                    category,
                    transaction_type,
                    amount,
                    payment_method
                )

                logger.info("Transaction added successfully")

                st.success("Transaction added successfully!")

                st.rerun()

            else:
                st.error("Please enter a transaction description.")


    st.divider()
    render_section_heading("Edit Transaction")

    df = load_transactions()

    if not df.empty:

        transaction_ids = df["Transaction_ID"].tolist()

        selected_id = st.selectbox(
            "Select Transaction to Edit",
            transaction_ids
        )

        selected_transaction = df[
            df["Transaction_ID"] == selected_id
        ].iloc[0]

        with st.form("edit_transaction_form"):

            col1, col2 = st.columns(2)

            with col1:
                edit_description = st.text_input(
                    "Description",
                    value=selected_transaction["Description"]
                )

                categories = [
                    "Food", "Transport", "Shopping", "Entertainment",
                    "Bills", "Health", "Education", "Salary",
                    "Freelance", "Investment"
                ]

                edit_category = st.selectbox(
                    "Category",
                    categories,
                    index=categories.index(selected_transaction["Category"])
                )

                edit_type = st.selectbox(
                    "Transaction Type",
                    ["Expense", "Income"],
                    index=["Expense", "Income"].index(selected_transaction["Type"])
                )

            with col2:
                edit_amount = st.number_input(
                    "Amount (₹)",
                    min_value=1.0,
                    value=float(selected_transaction["Amount"]),
                    step=100.0
                )

                edit_date = st.date_input(
                    "Transaction Date",
                    value=pd.to_datetime(selected_transaction["Date"]).date()
                )

                payment_methods = [
                    "UPI", "Cash", "Credit Card", "Debit Card", "Net Banking"
                ]

                edit_payment = st.selectbox(
                    "Payment Method",
                    payment_methods,
                    index=payment_methods.index(selected_transaction["Payment_Method"])
                )

            update_submitted = st.form_submit_button(
                "Update Transaction",
                use_container_width=True
            )

            if update_submitted:

                if edit_description.strip():

                    result = update_transaction(
                        selected_id,
                        str(edit_date),
                        edit_description,
                        edit_category,
                        edit_type,
                        edit_amount,
                        edit_payment
                    )

                    if result:
                        logger.info("Transaction updated successfully")

                        st.success("Transaction updated successfully!")
                        st.rerun()

                else:
                    st.error("Description cannot be empty.")


    st.divider()
    render_section_heading("Delete Transaction")

    df = load_transactions()

    if not df.empty:

        delete_transaction_id = st.selectbox(
            "Select Transaction to Delete",
            df["Transaction_ID"].tolist(),
            key="delete_transaction_select"
        )

        selected_delete_transaction = df[
            df["Transaction_ID"] == delete_transaction_id
        ].iloc[0]

        render_subsection_heading("Transaction Details")
        st.write(f"Description: {selected_delete_transaction['Description']}")
        st.write(f"Category: {selected_delete_transaction['Category']}")
        st.write(f"Amount: ₹{selected_delete_transaction['Amount']:,.2f}")

        confirm_delete = st.checkbox(
            "I understand this transaction will be permanently deleted."
        )

        if st.button("Delete Transaction", use_container_width=True):

            if confirm_delete:

                result = delete_transaction(delete_transaction_id)

                if result:
                    logger.info("Transaction deleted successfully")

                    st.success("Transaction deleted successfully!")
                    st.rerun()

            else:
                st.warning("Please confirm before deleting.")


elif page == "Budgets":

    # Budgets Page Header
    render_page_header(
        eyebrow="PLAN & CONTROL",
        title="Budget Management",
        description="Set spending limits, monitor your expenses, and stay in control of your monthly finances."
    )

    budget_status = calculate_budget_status()

    budget_status = calculate_budget_status()

    budget_data = []

    for category, data in budget_status.items():

        budget_data.append({
            "Category": category,
            "Monthly Budget": data["Budget"],
            "Spent": data["Spent"],
            "Remaining": data["Remaining"],
            "Status": "Exceeded" if data["Exceeded"] else "Within Budget"
        })

    budget_df = pd.DataFrame(budget_data)

    st.dataframe(
        budget_df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Monthly Budget": st.column_config.NumberColumn(
                "Monthly Budget (₹)", format="₹%.2f"
            ),
            "Spent": st.column_config.NumberColumn(
                "Spent (₹)", format="₹%.2f"
            ),
            "Remaining": st.column_config.NumberColumn(
                "Remaining (₹)", format="₹%.2f"
            )
        }
    )


    total_budget = sum(data["Budget"] for data in budget_status.values())

    total_spent = sum(data["Spent"] for data in budget_status.values())

    total_remaining = total_budget - total_spent

    render_section_heading("Monthly Budget Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Budget",
            f"₹{total_budget:,.2f}"
        )

    with col2:
        st.metric(
            "Total Spent",
            f"₹{total_spent:,.2f}"
        )

    with col3:
        st.metric(
            "Remaining Budget",
            f"₹{total_remaining:,.2f}"
        )


    if total_budget > 0:
        overall_progress = total_spent / total_budget

        st.write("**Overall Budget Usage**")

        st.progress(min(overall_progress, 1.0))

        st.caption(f"{overall_progress * 100:.1f}% of your total monthly budget used.")


    render_section_heading("Budget Usage")

    for category, data in budget_status.items():

        budget = data["Budget"]
        spent = data["Spent"]

        progress = spent / budget

        render_subsection_heading( f"{category} — ₹{spent:,.2f} / ₹{budget:,.2f}" )

        st.progress(min(progress, 1.0))

        if data["Exceeded"]:
            st.error(f"{category} budget exceeded!")
        elif progress >= 0.8:
            st.warning(f"{category} budget is almost exhausted!")
        else:
            st.success(f"{category} budget is on track!")


    render_section_heading("Update Monthly Budgets")

    selected_category = st.selectbox(
        "Select Category",
        list(load_budgets().keys())
    )

    current_budget = load_budgets()[selected_category]

    new_budget = st.number_input(
        "New Monthly Budget (₹)",
        min_value=1.0,
        value=float(current_budget),
        step=500.0
    )

    if "budget_success" not in st.session_state:
        st.session_state.budget_success = None

    if st.session_state.budget_success:
        st.success(st.session_state.budget_success)
        st.session_state.budget_success = None

    if st.button("Update Budget", use_container_width=True):

        update_budget(selected_category, new_budget)

        logger.info("Monthly budget updated successfully")

        st.session_state.budget_success = (
            f"{selected_category} budget updated successfully!"
        )

        st.rerun()


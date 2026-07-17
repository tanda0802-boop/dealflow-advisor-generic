import streamlit as st
import pandas as pd

st.set_page_config(page_title="DealFlow Advisor", layout="wide")

CLIENT = {
    "name": "Sakura Industries",
    "industry": "Diversified Industrial Technology & Infrastructure",
    "headquarters": "Tokyo, Japan",
    "objective": "Expand into U.S. AI Infrastructure",
}

STRATEGIES = {
    "A": {
        "name": "Acquire an AI Infrastructure Platform",
        "profile": "Acquire an established AI infrastructure platform.",
        "capital": "High",
        "complexity": "High",
        "time": "Medium",
        "alignment": "High",
        "assessment": "Suitable",
        "risks": [
            "Valuation",
            "Integration",
            "Customer concentration",
        ],
        "rationale": (
            "Provides the fastest route to owning AI infrastructure, but "
            "requires the highest capital commitment and integration effort."
        ),
        "financing": [
            "Bridge acquisition facility",
            "Term loan or bond take-out",
            "Sakura equity contribution",
        ],
    },
    "B": {
        "name": "Acquire an AI Infrastructure Supplier",
        "profile": (
            "Acquire a critical supplier to the AI infrastructure market."
        ),
        "capital": "Medium",
        "complexity": "Medium",
        "time": "Medium",
        "alignment": "Medium-High",
        "assessment": "Preferred",
        "risks": [
            "Technology adoption",
            "Customer concentration",
            "Execution",
        ],
        "rationale": (
            "Offers the strongest balance of strategic fit, execution "
            "feasibility and capital efficiency while leveraging Sakura's "
            "industrial capabilities."
        ),
        "financing": [
            "Bridge acquisition facility",
            "Term loan and/or bond take-out",
            "Sakura equity contribution",
        ],
    },
    "C": {
        "name": "Make a Strategic Financial Investment",
        "profile": (
            "Take a minority stake in an existing AI infrastructure platform."
        ),
        "capital": "Low",
        "complexity": "Low",
        "time": "Fast",
        "alignment": "Medium",
        "assessment": "Limited Fit",
        "risks": [
            "Limited influence",
            "Governance rights",
            "Partner dependence",
        ],
        "rationale": (
            "Provides rapid exposure and financial flexibility, but offers "
            "limited operating control and fewer opportunities to shape "
            "execution."
        ),
        "financing": [
            "Balance-sheet investment",
            "Convertible preferred investment",
            "Joint-venture structure",
        ],
    },
}

TARGETS = {
    "A": [
        {
            "Company": "NorthStar Compute",
            "Investment Rationale": (
                "Immediate AI platform with recurring enterprise revenues"
            ),
            "Transaction Receptivity": "Medium",
            "Key Risks": (
                "High valuation and hyperscaler concentration"
            ),
            "AI Assessment": "Preferred",
        },
        {
            "Company": "Frontier AI Data Systems",
            "Investment Rationale": (
                "Established AI data-center platform with meaningful scale"
            ),
            "Transaction Receptivity": "Low",
            "Key Risks": (
                "Large transaction size and complex integration"
            ),
            "AI Assessment": "Suitable",
        },
    ],
    "B": [
        {
            "Company": "ThermaFlow Systems",
            "Investment Rationale": (
                "Leading liquid-cooling solutions supporting AI "
                "data-center expansion"
            ),
            "Transaction Receptivity": "High",
            "Key Risks": (
                "Technology adoption and customer concentration"
            ),
            "AI Assessment": "Preferred",
        },
        {
            "Company": "Vector Power Controls",
            "Investment Rationale": (
                "Power infrastructure critical to AI data centers"
            ),
            "Transaction Receptivity": "Medium",
            "Key Risks": (
                "Execution risk during rapid market expansion"
            ),
            "AI Assessment": "Suitable",
        },
    ],
    "C": [
        {
            "Company": "NorthStar Compute",
            "Investment Rationale": (
                "Immediate AI exposure while preserving financial flexibility"
            ),
            "Transaction Receptivity": "Medium",
            "Key Risks": (
                "Limited governance rights and premium valuation"
            ),
            "AI Assessment": "Preferred",
        },
        {
            "Company": "Helix Compute Services",
            "Investment Rationale": (
                "High-growth AI compute exposure through a minority investment"
            ),
            "Transaction Receptivity": "High",
            "Key Risks": (
                "Early-stage profitability and future capital requirements"
            ),
            "AI Assessment": "Suitable",
        },
    ],
}

PAGES = [
    "Client Context",
    "Strategic Alternatives",
    "Candidate Companies",
    "SMBC Financing Proposal",
]

DEFAULT_STATE = {
    "page_selector": "Client Context",
    "strategy": None,
    "company": None,
}

for key, default_value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = default_value

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 1rem;
        max-width: 1500px;
    }

    h1 {
        font-size: 1.35rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.1rem !important;
    }

    h3 {
        font-size: 1rem !important;
        margin-top: 0.9rem !important;
    }

    [data-testid="stCaptionContainer"] {
        font-size: 0.82rem !important;
    }

    table,
    table ul,
    table li {
        font-size: 0.82rem !important;
        line-height: 1.25 !important;
    }

    button[kind="primary"] {
        background-color: #17365d !important;
        border-color: #17365d !important;
    }

    button:disabled,
    button[disabled] {
        background-color: #7b8493 !important;
        border-color: #667085 !important;
        color: #ffffff !important;
        opacity: 1 !important;
        cursor: not-allowed !important;
    }

    .label {
        color: #6b7280;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.05em;
        text-transform: uppercase;
    }

    .value {
        color: #172033;
        font-size: 0.95rem;
        margin-top: 1px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def render_role_table(ai_role: str, banker_role: str) -> None:
    st.html(
        f"""
        <table style="
            width:100%;
            border-collapse:collapse;
            margin-bottom:0.8rem;
        ">
            <thead>
                <tr style="background:#f4f6f8;">
                    <th style="
                        width:50%;
                        padding:7px 9px;
                        text-align:left;
                        border:1px solid #d8dee8;
                    ">
                        AI Role
                    </th>
                    <th style="
                        width:50%;
                        padding:7px 9px;
                        text-align:left;
                        border:1px solid #d8dee8;
                    ">
                        SMBC Banker Role
                    </th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="
                        padding:8px 9px;
                        vertical-align:top;
                        border:1px solid #d8dee8;
                    ">
                        {ai_role}
                    </td>
                    <td style="
                        padding:8px 9px;
                        vertical-align:top;
                        border:1px solid #d8dee8;
                    ">
                        {banker_role}
                    </td>
                </tr>
            </tbody>
        </table>
        """
    )


st.sidebar.markdown("### Workflow")

page = st.sidebar.radio(
    "Stage",
    PAGES,
    key="page_selector",
    label_visibility="collapsed",
    format_func=lambda stage: (
        stage if stage == PAGES[0] else f"↓  {stage}"
    ),
)

st.title(f"DealFlow Advisor – {page}")
st.caption("AI-Assisted Investment Banking Pilot")


if page == "Client Context":
    st.markdown(
        f"""
        <div style="
            font-size:1.55rem;
            font-weight:700;
            color:#172033;
            margin-bottom:2px;
        ">
            {CLIENT["name"]}
        </div>
        <div style="
            font-size:0.95rem;
            color:#6b7280;
            margin-bottom:16px;
        ">
            {CLIENT["industry"]}
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            f"""
            <div class="label">Location</div>
            <div class="value">{CLIENT["headquarters"]}</div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="label">Strategy</div>
            <div class="value">{CLIENT["objective"]}</div>
            """,
            unsafe_allow_html=True,
        )


elif page == "Strategic Alternatives":
    render_role_table(
        ai_role=(
            "Evaluates and ranks strategic alternatives using alignment, "
            "capital, complexity, timeline and principal risks. "
            "<strong>Outcome: Option B ranked highest.</strong>"
        ),
        banker_role=(
            "Reviews AI insights, applies judgment, and advises on strategic "
            "alternatives, target selection and acquisition financing."
        ),
    )

    comparison = pd.DataFrame(
        [
            {
                "Option": code,
                "Strategy": strategy["name"],
                "Capital": strategy["capital"],
                "Complexity": strategy["complexity"],
                "Timeline": strategy["time"],
                "Alignment": strategy["alignment"],
                "Key Risks": strategy["risks"],
                "AI Assessment": strategy["assessment"],
            }
            for code, strategy in STRATEGIES.items()
        ]
    )

    rows = ""

    for _, row in comparison.iterrows():
        risk_items = "".join(
            f"<li>{risk}</li>"
            for risk in row["Key Risks"]
        )

        assessment = (
            "Preferred ⭐"
            if row["AI Assessment"] == "Preferred"
            else row["AI Assessment"]
        )

        rows += f"""
        <tr style="border-bottom:1px solid #d8dee8;">
            <td style="padding:7px;vertical-align:top;">
                {row["Option"]}
            </td>
            <td style="padding:7px;vertical-align:top;">
                {row["Strategy"]}
            </td>
            <td style="padding:7px;vertical-align:top;">
                {row["Capital"]}
            </td>
            <td style="padding:7px;vertical-align:top;">
                {row["Complexity"]}
            </td>
            <td style="padding:7px;vertical-align:top;">
                {row["Timeline"]}
            </td>
            <td style="padding:7px;vertical-align:top;">
                {row["Alignment"]}
            </td>
            <td style="padding:7px;vertical-align:top;">
                <ul style="margin:0;padding-left:15px;">
                    {risk_items}
                </ul>
            </td>
            <td style="padding:7px;vertical-align:top;">
                <strong>{assessment}</strong>
            </td>
        </tr>
        """

    st.html(
        f"""
        <table style="
            width:100%;
            border-collapse:collapse;
        ">
            <thead>
                <tr style="background:#f4f6f8;">
                    <th style="padding:7px;text-align:left;">Option</th>
                    <th style="padding:7px;text-align:left;">Strategy</th>
                    <th style="padding:7px;text-align:left;">Capital</th>
                    <th style="padding:7px;text-align:left;">Complexity</th>
                    <th style="padding:7px;text-align:left;">Timeline</th>
                    <th style="padding:7px;text-align:left;">Alignment</th>
                    <th style="padding:7px;text-align:left;">Key Risks</th>
                    <th style="padding:7px;text-align:left;">
                        AI Assessment
                    </th>
                </tr>
            </thead>
            <tbody>
                {rows}
            </tbody>
        </table>
        """
    )

    def confirm_strategy() -> None:
        selected = st.session_state.strategy_selection
        st.session_state.strategy = selected
        st.session_state.company = None
        st.session_state.page_selector = "Candidate Companies"

    with st.expander(
        "Select a Strategy and Review Details",
        expanded=True,
    ):
        selected_code = st.radio(
            "Select Strategy",
            list(STRATEGIES.keys()),
            format_func=lambda code: code,
            key="strategy_selection",
            horizontal=True,
        )

        st.button(
            "Proceed to Candidate Screening",
            type="primary",
            on_click=confirm_strategy,
        )

        st.caption(
            "Pilot Scope: End-to-end workflow demonstrated for Option B."
        )

        selected_strategy = STRATEGIES[selected_code]

        st.markdown("---")

        st.markdown(
            f"**Strategy Detail:** {selected_strategy['profile']}"
        )

        st.markdown(
            f"**Rationale:** {selected_strategy['rationale']}"
        )

        st.markdown("**Financing Options:**")

        for item in selected_strategy["financing"]:
            st.markdown(f"- {item}")


elif page == "Candidate Companies":
    if not st.session_state.strategy:
        st.warning(
            "Select and confirm a strategic alternative before reviewing "
            "candidates."
        )

    else:
        strategy_code = st.session_state.strategy
        candidates = TARGETS[strategy_code]
        preferred_candidate = candidates[0]

        st.markdown(
            f"**Selected Strategy:** "
            f"{STRATEGIES[strategy_code]['name']}"
        )

        render_role_table(
            ai_role=(
                "Screens and prioritizes candidates using strategic fit, "
                "transaction attractiveness and execution considerations. "
                f"<strong>Outcome: {preferred_candidate['Company']} "
                "ranked highest.</strong>"
            ),
            banker_role=(
                "Reviews the shortlist, validates the analysis, applies "
                "judgment, and advises on target selection and acquisition "
                "financing."
            ),
        )

        candidate_rows = ""

        for candidate in candidates:
            assessment = (
                "Preferred ⭐"
                if candidate["AI Assessment"] == "Preferred"
                else candidate["AI Assessment"]
            )

            candidate_rows += f"""
            <tr style="border-bottom:1px solid #d8dee8;">
                <td style="padding:8px;vertical-align:top;">
                    <strong>{candidate["Company"]}</strong>
                </td>
                <td style="padding:8px;vertical-align:top;">
                    {candidate["Investment Rationale"]}
                </td>
                <td style="padding:8px;vertical-align:top;">
                    {candidate["Transaction Receptivity"]}
                </td>
                <td style="padding:8px;vertical-align:top;">
                    {candidate["Key Risks"]}
                </td>
                <td style="padding:8px;vertical-align:top;">
                    <strong>{assessment}</strong>
                </td>
            </tr>
            """

        st.html(
            f"""
            <table style="
                width:100%;
                border-collapse:collapse;
            ">
                <thead>
                    <tr style="background:#f4f6f8;">
                        <th style="padding:8px;text-align:left;">
                            Company
                        </th>
                        <th style="padding:8px;text-align:left;">
                            Investment Rationale
                        </th>
                        <th style="padding:8px;text-align:left;">
                            Receptivity
                        </th>
                        <th style="padding:8px;text-align:left;">
                            Key Risks
                        </th>
                        <th style="padding:8px;text-align:left;">
                            AI Assessment
                        </th>
                    </tr>
                </thead>
                <tbody>
                    {candidate_rows}
                </tbody>
            </table>
            """
        )

        st.markdown(
            "<div style='height:12px;'></div>",
            unsafe_allow_html=True,
        )

        if strategy_code == "B":

            def prepare_proposal() -> None:
                st.session_state.company = preferred_candidate["Company"]
                st.session_state.page_selector = "SMBC Financing Proposal"

            st.button(
                f"Prepare SMBC Financing Proposal for "
                f"{preferred_candidate['Company']}",
                type="primary",
                on_click=prepare_proposal,
            )

            st.caption(
                "The preferred Option B candidate is developed in detail "
                "for this pilot."
            )

        else:
            st.caption(
                "Detailed pilot analysis is available for Option B."
            )


elif page == "SMBC Financing Proposal":
    render_role_table(
        ai_role=(
            "Generates the initial draft of the Credit Committee memorandum "
            "using the selected strategy, target screening, financing "
            "structure and credit analysis."
        ),
        banker_role=(
            "Reviews, challenges and edits the draft; finalizes the financing "
            "proposal; and submits the proposed SMBC credit exposure for "
            "internal approval."
        ),
    )

    if (
        st.session_state.strategy != "B"
        or st.session_state.company != "ThermaFlow Systems"
    ):
        st.warning(
            "This pilot develops an SMBC financing proposal for Option B "
            "and ThermaFlow Systems only."
        )

    else:
        st.markdown("### SMBC Proposal")

        st.write(
            "Following Sakura Industries' selection of ThermaFlow Systems "
            "as the preferred acquisition target, SMBC proposes to provide "
            "acquisition financing to support the transaction."
        )

        st.markdown("### Financing Structure")

        for item in [
            "Bridge acquisition facility",
            "SMBC underwriting commitment",
            "Syndication strategy",
            "Target retained lending exposure",
            "Commercial and credit terms",
        ]:
            st.markdown(f"- {item}")

        st.markdown("### Recommendation to SMBC Credit Committee")

        st.write(
            "Approve the proposed financing package, subject to:"
        )

        for item in [
            "Completion of due diligence",
            "Confirmation of the final transaction structure",
            "Internal Risk, Legal and Compliance approvals",
        ]:
            st.markdown(f"- {item}")

        st.markdown("### Illustrative Transaction Structure")

        transaction_structure = [
            (
                "Acquisition Structure",
                "100% equity acquisition",
            ),
            (
                "Transaction Type",
                "Friendly negotiated transaction",
            ),
            (
                "Acquisition Financing",
                "Bridge acquisition facility at closing",
            ),
            (
                "Permanent Financing",
                "Term loan and/or bond issuance following closing",
            ),
            (
                "Sakura Equity Contribution",
                "20–30% illustrative contribution",
            ),
        ]

        transaction_rows = "".join(
            f"""
            <tr style="border-bottom:1px solid #d8dee8;">
                <td style="padding:8px;font-weight:600;">
                    {component}
                </td>
                <td style="padding:8px;">
                    {proposal}
                </td>
            </tr>
            """
            for component, proposal in transaction_structure
        )

        st.html(
            f"""
            <table style="
                width:100%;
                border-collapse:collapse;
            ">
                <thead>
                    <tr style="background:#f4f6f8;">
                        <th style="padding:8px;text-align:left;">
                            Component
                        </th>
                        <th style="padding:8px;text-align:left;">
                            Proposal
                        </th>
                    </tr>
                </thead>
                <tbody>
                    {transaction_rows}
                </tbody>
            </table>
            """
        )

        st.markdown("### Key Credit Considerations")

        for item in [
            "Customer concentration and revenue diversification",
            "Integration execution and operational synergies",
            "Purchase-price discipline and valuation sensitivity",
            "Leverage profile and debt-service capacity",
            "Long-term demand outlook for AI infrastructure",
        ]:
            st.markdown(f"- {item}")

        st.markdown("### Key Conditions for Approval")

        for item in [
            "Completion of financial due diligence",
            "Completion of legal, tax and commercial due diligence",
            "Management meetings completed with satisfactory outcomes",
            "Preliminary valuation within the approved acquisition range",
            "Internal Risk, Legal and Compliance approvals obtained",
        ]:
            st.markdown(f"- {item}")

        st.markdown(
            "**AI-supported analysis. Banker-reviewed recommendation.**"
        )

        st.button(
            "Generate Draft Credit Committee Memo",
            disabled=True,
        )

        st.caption(
            "AI-generated draft memorandum available in the next pilot release."
        )

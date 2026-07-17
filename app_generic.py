import streamlit as st
import pandas as pd

st.set_page_config(page_title="DealFlow Advisor", layout="wide")

CLIENT = {
    "name": "Apex Industrial Group",
    "industry": "Diversified Industrial Technology & Infrastructure",
    "headquarters": "Chicago, Illinois",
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
        "ai_assessment": "Suitable",
        "risks": ["Valuation", "Integration", "Customer concentration"],
        "rationale": (
            "Provides the fastest path to owning AI infrastructure, but requires "
            "the highest capital commitment and integration effort."
        ),
        "financing": [
            "Bridge acquisition facility",
            "Term loan or bond take-out",
            "Buyer equity contribution",
        ],
    },
    "B": {
        "name": "Acquire an AI Infrastructure Supplier",
        "profile": "Acquire a critical supplier to the AI infrastructure market.",
        "capital": "Medium",
        "complexity": "Medium",
        "time": "Medium",
        "alignment": "Medium-High",
        "ai_assessment": "Preferred",
        "risks": ["Technology adoption", "Customer concentration", "Execution"],
        "rationale": (
            "Offers the strongest balance of strategic fit, execution feasibility, "
            "and capital efficiency while leveraging the buyer's industrial capabilities."
        ),
        "financing": [
            "Bridge acquisition facility",
            "Term loan and/or bond take-out",
            "Buyer equity contribution",
        ],
    },
    "C": {
        "name": "Make a Strategic Financial Investment",
        "profile": "Take a minority stake in an existing AI infrastructure platform.",
        "capital": "Low",
        "complexity": "Low",
        "time": "Fast",
        "alignment": "Medium",
        "ai_assessment": "Limited Fit",
        "risks": ["Limited influence", "Governance rights", "Partner dependence"],
        "rationale": (
            "Provides rapid exposure and financial flexibility, but offers limited "
            "operating control and fewer opportunities to shape execution."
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
            "Investment Rationale": "Immediate AI platform with recurring enterprise revenues",
            "Transaction Receptivity": "Medium",
            "Key Risks": "High valuation and hyperscaler concentration",
            "AI Assessment": "Preferred",
        },
        {
            "Company": "Frontier AI Data Systems",
            "Investment Rationale": "Established AI data-center platform with meaningful scale",
            "Transaction Receptivity": "Low",
            "Key Risks": "Large transaction size and complex integration",
            "AI Assessment": "Suitable",
        },
    ],
    "B": [
        {
            "Company": "ThermaFlow Systems",
            "Investment Rationale": (
                "Leading liquid-cooling solutions supporting AI data-center expansion"
            ),
            "Transaction Receptivity": "High",
            "Key Risks": "Technology adoption and customer concentration",
            "AI Assessment": "Preferred",
        },
        {
            "Company": "Vector Power Controls",
            "Investment Rationale": "Power infrastructure critical to AI data centers",
            "Transaction Receptivity": "Medium",
            "Key Risks": "Execution risk during rapid market expansion",
            "AI Assessment": "Suitable",
        },
    ],
    "C": [
        {
            "Company": "NorthStar Compute",
            "Investment Rationale": "Immediate AI exposure while preserving financial flexibility",
            "Transaction Receptivity": "Medium",
            "Key Risks": "Limited governance rights and premium valuation",
            "AI Assessment": "Preferred",
        },
        {
            "Company": "Helix Compute Services",
            "Investment Rationale": "High-growth AI compute exposure through a minority investment",
            "Transaction Receptivity": "High",
            "Key Risks": "Early-stage profitability and future capital requirements",
            "AI Assessment": "Suitable",
        },
    ],
}

PAGES = [
    "Client Context",
    "Strategic Alternatives",
    "Candidate Companies",
    "Financing Recommendation",
]

if "page_selector" not in st.session_state:
    st.session_state.page_selector = "Client Context"
if "strategy" not in st.session_state:
    st.session_state.strategy = None
if "company" not in st.session_state:
    st.session_state.company = None

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 1rem;
        max-width: 1500px;
    }
    h1 {
        font-size: 1.35rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.15rem !important;
    }
    h2 {
        font-size: 1.08rem !important;
        margin-top: 0.6rem !important;
        margin-bottom: 0.55rem !important;
    }
    h3 {
        font-size: 1rem !important;
        margin-top: 0.9rem !important;
    }
    [data-testid="stCaptionContainer"] {
        font-size: 0.82rem !important;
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
    table {
        font-size: 0.87rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

def render_role_table(ai_role: str, advisor_role: str) -> None:
    """Show AI and advisory team responsibilities in a compact table."""
    st.html(
        f"""
        <table style="width:100%;border-collapse:collapse;font-size:0.82rem;margin-bottom:0.8rem;">
            <thead>
                <tr style="background:#f4f6f8;">
                    <th style="width:50%;padding:7px 9px;text-align:left;border:1px solid #d8dee8;">AI Role</th>
                    <th style="width:50%;padding:7px 9px;text-align:left;border:1px solid #d8dee8;">Advisory Team Role</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="padding:8px 9px;vertical-align:top;border:1px solid #d8dee8;line-height:1.3;">{ai_role}</td>
                    <td style="padding:8px 9px;vertical-align:top;border:1px solid #d8dee8;line-height:1.3;">{advisor_role}</td>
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
    format_func=lambda stage: stage if stage == PAGES[0] else f"↓  {stage}",
)

st.title(f"DealFlow Advisor – {page}")

if page == "Client Context":
    st.caption("AI-enabled investment banking workflow")

    st.markdown(
        f"""
        <div style="font-size:1.55rem;font-weight:700;color:#172033;margin-bottom:2px;">
            {CLIENT["name"]}
        </div>
        <div style="font-size:0.95rem;color:#6b7280;margin-bottom:16px;">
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
            "Evaluates and ranks the strategic alternatives using strategic alignment, "
            "capital requirements, execution complexity, timeline and principal risks. "
            "<strong>Outcome: Option B ranked highest.</strong>"
        ),
        advisor_role=(
            "Reviews AI insights, applies judgment, and advises on strategic alternatives, "
            "target selection and acquisition financing."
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
                "AI Assessment": strategy["ai_assessment"],
            }
            for code, strategy in STRATEGIES.items()
        ]
    )

    rows = ""
    for _, row in comparison.iterrows():
        risk_items = "".join(f"<li>{risk}</li>" for risk in row["Key Risks"])
        assessment = "Preferred ⭐" if row["AI Assessment"] == "Preferred" else row["AI Assessment"]
        rows += f"""
        <tr style="border-bottom:1px solid #d8dee8;">
            <td style="padding:8px;vertical-align:top;">{row["Option"]}</td>
            <td style="padding:8px;vertical-align:top;">{row["Strategy"]}</td>
            <td style="padding:8px;vertical-align:top;">{row["Capital"]}</td>
            <td style="padding:8px;vertical-align:top;">{row["Complexity"]}</td>
            <td style="padding:8px;vertical-align:top;">{row["Timeline"]}</td>
            <td style="padding:8px;vertical-align:top;">{row["Alignment"]}</td>
            <td style="padding:8px;vertical-align:top;"><ul style="margin:0;padding-left:16px;">{risk_items}</ul></td>
            <td style="padding:8px;vertical-align:top;"><strong>{assessment}</strong></td>
        </tr>
        """

    st.html(
        f"""
        <table style="width:100%;border-collapse:collapse;font-size:0.82rem;">
            <thead>
                <tr style="background:#f4f6f8;">
                    <th style="padding:8px;text-align:left;">Option</th>
                    <th style="padding:8px;text-align:left;">Strategy</th>
                    <th style="padding:8px;text-align:left;">Capital</th>
                    <th style="padding:8px;text-align:left;">Complexity</th>
                    <th style="padding:8px;text-align:left;">Timeline</th>
                    <th style="padding:8px;text-align:left;">Alignment</th>
                    <th style="padding:8px;text-align:left;">Key Risks</th>
                    <th style="padding:8px;text-align:left;">AI Assessment</th>
                </tr>
            </thead>
            <tbody>{rows}</tbody>
        </table>
        """
    )

    def confirm_strategy() -> None:
        st.session_state.strategy = st.session_state.strategy_selection
        st.session_state.company = None
        st.session_state.page_selector = "Candidate Companies"

    with st.expander("Select a Strategy and Review Details", expanded=True):
        selected_code = st.radio(
            "Select Strategy",
            list(STRATEGIES.keys()),
            format_func=lambda code: f"Option {code}",
            key="strategy_selection",
            horizontal=True,
        )
        st.button("Proceed to Candidate Screening", type="primary", on_click=confirm_strategy)
        st.caption("Pilot scope: Only Option B is developed end to end in this MVP.")
        selected_strategy = STRATEGIES[selected_code]
        st.markdown("---")
        st.markdown(f"**Strategy Detail:** {selected_strategy['profile']}")
        st.markdown(f"**Rationale:** {selected_strategy['rationale']}")
        st.markdown("**Financing Options:**")
        for item in selected_strategy["financing"]:
            st.markdown(f"- {item}")

elif page == "Candidate Companies":
    if not st.session_state.strategy:
        st.warning("Select and confirm a strategic alternative before reviewing candidates.")
    else:
        code = st.session_state.strategy
        candidates = TARGETS[code]
        preferred_candidate = candidates[0]

        st.markdown(f"**Selected Strategy:** {STRATEGIES[code]['name']}")

        render_role_table(
            ai_role=(
                "Screens and prioritizes acquisition candidates using strategic fit, "
                "transaction attractiveness and execution considerations. "
                f"<strong>Outcome: {preferred_candidate['Company']} ranked highest.</strong>"
            ),
            advisor_role=(
                "Reviews the shortlist, validates the analysis, applies judgment, "
                "and advises on target selection and acquisition financing."
            ),
        )

        candidate_rows = ""
        for candidate in candidates:
            assessment = "Preferred ⭐" if candidate["AI Assessment"] == "Preferred" else candidate["AI Assessment"]
            candidate_rows += f"""
            <tr style="border-bottom:1px solid #d8dee8;">
                <td style="padding:8px;vertical-align:top;"><strong>{candidate['Company']}</strong></td>
                <td style="padding:8px;vertical-align:top;">{candidate['Investment Rationale']}</td>
                <td style="padding:8px;vertical-align:top;">{candidate['Transaction Receptivity']}</td>
                <td style="padding:8px;vertical-align:top;">{candidate['Key Risks']}</td>
                <td style="padding:8px;vertical-align:top;"><strong>{assessment}</strong></td>
            </tr>
            """

        st.html(
            f"""
            <table style="width:100%;border-collapse:collapse;font-size:0.82rem;">
                <thead>
                    <tr style="background:#f4f6f8;">
                        <th style="padding:8px;text-align:left;">Company</th>
                        <th style="padding:8px;text-align:left;">Investment Rationale</th>
                        <th style="padding:8px;text-align:left;">Receptivity</th>
                        <th style="padding:8px;text-align:left;">Key Risks</th>
                        <th style="padding:8px;text-align:left;">AI Assessment</th>
                    </tr>
                </thead>
                <tbody>{candidate_rows}</tbody>
            </table>
            """
        )

        if code == "B":
            def prepare_recommendation() -> None:
                st.session_state.company = preferred_candidate["Company"]
                st.session_state.page_selector = "Financing Recommendation"

            st.button(
                f"Prepare Financing Recommendation for {preferred_candidate['Company']}",
                type="primary",
                on_click=prepare_recommendation,
            )
            st.caption("The preferred Option B candidate is developed in detail for this pilot.")
        else:
            st.caption("Detailed pilot analysis is available for Option B.")

elif page == "Financing Recommendation":
    render_role_table(
        ai_role=(
            "Generates the initial draft of the Credit Committee memorandum using "
            "the selected strategy, target screening, proposed financing structure "
            "and supporting credit analysis."
        ),
        advisor_role=(
            "Reviews, challenges and edits the draft memorandum, finalizes the "
            "financing recommendation, and submits the proposed credit exposure "
            "for internal approval."
        ),
    )

    if st.session_state.strategy != "B" or st.session_state.company != "ThermaFlow Systems":
        st.warning("This pilot develops a financing recommendation for Option B and ThermaFlow Systems only.")
    else:
        st.markdown(
            """
            <div style="font-size:1.25rem;font-weight:700;color:#172033;margin-bottom:0.15rem;">
                ThermaFlow Systems
            </div>
            <div style="font-size:0.88rem;color:#667085;margin-bottom:0.9rem;">
                Proposed acquisition financing for Apex Industrial Group
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Recommendation to Credit Committee")
        st.write(
            "The deal team recommends approval of the proposed acquisition financing "
            "commitment for Apex Industrial Group, including the bridge facility, "
            "proposed underwriting and hold exposure, and key credit terms, subject to "
            "completion of due diligence and confirmation of the final transaction structure."
        )

        st.markdown("### Recommended Transaction Structure")
        transaction_rows = [
            ("Acquisition Structure", "100% equity acquisition"),
            ("Transaction Type", "Friendly negotiated transaction"),
            ("Acquisition Financing", "Bridge acquisition facility at closing"),
            ("Permanent Financing", "Term loan and/or bond issuance following closing"),
            ("Buyer Equity Contribution", "20–30% illustrative contribution to maintain target leverage"),
        ]
        transaction_html = "".join(
            f"<tr style='border-bottom:1px solid #d8dee8;'><td style='padding:8px;font-weight:600;'>{component}</td><td style='padding:8px;'>{recommendation}</td></tr>"
            for component, recommendation in transaction_rows
        )
        st.html(
            f"""
            <table style="width:100%;border-collapse:collapse;font-size:0.82rem;">
                <thead><tr style="background:#f4f6f8;"><th style="padding:8px;text-align:left;">Component</th><th style="padding:8px;text-align:left;">Recommendation</th></tr></thead>
                <tbody>{transaction_html}</tbody>
            </table>
            """
        )

        st.markdown("### Key Credit Considerations")
        for item in [
            "Customer concentration and revenue diversification",
            "Integration execution and realization of operational synergies",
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

        st.caption("Prepared by the advisory team using AI-assisted strategic and target screening.")
        st.button("Generate Draft Credit Committee Memo", disabled=True)
        st.caption("AI-generated draft memorandum available in the next release.")

import json
from pathlib import Path
import streamlit as st

from principia.schemas import ClientProfile
from principia.pipeline import analyze

st.set_page_config(page_title="Principia Wealth", layout="wide")
st.title("Principia Wealth")
st.caption("Auditable decision support for wealth advisors — educational prototype only.")

example_path = Path(__file__).parent / "examples" / "complex_client.json"
default_json = example_path.read_text()

left, right = st.columns([1, 1.6])

with left:
    st.subheader("Client profile")
    raw = st.text_area("Profile JSON", default_json, height=520)
    analyze_clicked = st.button("Analyze", type="primary", use_container_width=True)

if analyze_clicked:
    try:
        profile = ClientProfile.model_validate(json.loads(raw))
        result = analyze(profile)
    except Exception as exc:
        st.error(str(exc))
        st.stop()

    with right:
        st.subheader("Decision map")
        liq = result["liquidity"]
        c1, c2 = st.columns(2)
        c1.metric("Protected capital", f"${liq['protected_capital']:,.0f}")
        c2.metric("Long-term capital", f"${result['long_term_capital']:,.0f}")

        with st.expander("Facts / constraints / assumptions", expanded=True):
            st.markdown("**Facts**")
            for x in result["reasoning"]["facts"]:
                st.write("•", x)
            st.markdown("**Constraints**")
            for x in result["reasoning"]["constraints"]:
                st.write("•", x)
            st.markdown("**Assumptions**")
            for x in result["reasoning"]["assumptions"]:
                st.write(f"• {x['id']}: {x['statement']}")
            st.markdown("**Missing information**")
            for x in result["reasoning"]["missing_information"]:
                st.write("•", x)

        st.subheader("Candidate strategies")
        for s in result["strategies"]:
            label = " ← selected" if s["name"] == result["recommendation"]["name"] else ""
            st.write(
                f"**{s['name'].title()}{label}** — "
                f"{s['equity']:.0%} equity / {s['fixed_income']:.0%} fixed income"
            )

        st.subheader("Stress tests")
        selected = result["recommendation"]["name"]
        for x in result["stress_results"][selected]:
            st.write(
                f"**{x['scenario'].replace('_', ' ').title()}**: "
                f"{x['return']:.1%} → ${x['ending_value']:,.0f}"
            )

        st.subheader("What could make this wrong?")
        for challenge in result["challenges"]:
            with st.expander(
                f"{challenge['severity'].upper()}: {challenge['assumption']}"
            ):
                st.write("**Change:**", challenge["change"])
                st.write("**Impact:**", challenge["impact"])
                st.write(
                    "**Re-evaluation required:**",
                    "Yes" if challenge["reevaluation_required"] else "No",
                )

        st.info(
            "The selected strategy is a demo heuristic, not investment advice. "
            "A human advisor retains final responsibility."
        )

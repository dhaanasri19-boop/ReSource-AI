
import streamlit as st

st.set_page_config(
    page_title="ReSource AI",
    page_icon="♻️",
    layout="wide"
)

# --------------------------------
# CUSTOM UI STYLING
# --------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F5F9F6;
}

h1 {
    color: #176B45;
    font-weight: 800;
}

h2, h3 {
    color: #247653;
}

.stTabs [data-baseweb="tab"] {
    font-size: 16px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #176B45;
}

div[data-testid="stMetric"] {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #DCEADF;
}
.stButton > button {
    background-color: #176B45;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 22px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #0E5032;
    color: white;
    border: none;
}
            div[data-testid="stMetric"] {
    background: white;
    padding: 24px;
    border-radius: 15px;
    border: 1px solid #D5E8DA;
    box-shadow: 0 3px 10px rgba(0,0,0,0.05);
}

div[data-testid="stMetricLabel"] {
    color: #247653;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #176B45;
    font-weight: 800;
}
</style>
""", unsafe_allow_html=True)

# Initialize marketplace storage
if "listings" not in st.session_state:
    st.session_state.listings = []

if "requests" not in st.session_state:
    st.session_state.requests = []

st.title("♻️ ReSource AI")
st.subheader("Give Every Object a Second Life")
st.write("Turning unused materials into new possibilities.")

tab1, tab2, tab3 = st.tabs([
    "🔍 Second-Life Discovery",
    "🤝 Smart Reuse Marketplace",
    "🌍 Environmental Impact"
])

# --------------------------------
# TAB 1: REUSE RECOMMENDATIONS
# --------------------------------

with tab1:

    st.header("Discover the Hidden Value")

    uploaded_file = st.file_uploader(
        "Upload your object photo",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        st.image(uploaded_file, width=300)

    material = st.selectbox(
        "Select material",
        ["Cardboard", "Plastic", "Cloth", "Paper", "Glass"]
    )

    condition = st.selectbox(
        "Select condition",
        ["Good", "Average", "Poor"]
    )

    ideas = {
        "Cardboard": [
            ("Desk Organizer", 92,
             "Strong cardboard can hold stationery."),
            ("Storage Box", 85,
             "Can be reused for storage."),
            ("Photo Frame", 78,
             "Flat cardboard can support a frame.")
        ],
        "Plastic": [
            ("Plant Pot", 88,
             "Suitable containers can hold plants."),
            ("Storage Container", 85,
             "Can store small household objects."),
            ("Pen Holder", 80,
             "Can hold stationery.")
        ],
        "Cloth": [
            ("Reusable Bag", 90,
             "Suitable fabric can become a bag."),
            ("Cleaning Cloth", 85,
             "Fabric can be reused for cleaning."),
            ("Cushion Cover", 78,
             "Fabric pieces can become covers.")
        ],
        "Paper": [
            ("Notebook", 88,
             "Unused paper can become a notebook."),
            ("Gift Decoration", 82,
             "Paper can be reused for decoration."),
            ("Paper Organizer", 75,
             "Paper can become an organizer.")
        ],
        "Glass": [
            ("Decorative Jar", 90,
             "Suitable clean jars can be decorated."),
            ("Storage Jar", 85,
             "Can store suitable household items."),
            ("Flower Vase", 80,
             "A suitable jar can hold flowers.")
        ]
    }

    if st.button("✨ Discover Second Life"):

        if uploaded_file is None:
            st.warning("Please upload an image.")

        else:
            adjustment = {
                "Good": 0,
                "Average": -10,
                "Poor": -25
            }

            results = []

            for name, score, reason in ideas[material]:

                final_score = max(
                    0,
                    score + adjustment[condition]
                )

                results.append(
                    (name, final_score, reason)
                )

            results.sort(
                key=lambda x: x[1],
                reverse=True
            )

            st.header("Your Recommendations")

            for index, (name, score, reason) in enumerate(results):

                with st.container(border=True):

                    if index == 0:
                        st.success("🏆 Best Recommendation")

                    st.subheader(name)
                    st.metric("Feasibility Score", f"{score}/100")
                    st.progress(score / 100)
                    st.write(reason)

            st.caption(
                "Scores are prototype estimates, not verified measurements."
            )


# --------------------------------
# TAB 2: SMART REUSE MARKETPLACE
# --------------------------------

with tab2:

    st.header("🤝 Smart Reuse Marketplace")

    st.write(
        "Connect unused materials with people who need them."
    )

    owner_tab, seeker_tab, match_tab = st.tabs([
        "List Material",
        "Post Requirement",
        "Find Matches"
    ])

    # MATERIAL OWNER
    with owner_tab:

        st.subheader("List Your Unused Material")

        with st.form("listing_form"):

            item_name = st.text_input(
                "Material description",
                placeholder="Example: Cardboard boxes"
            )

            item_material = st.selectbox(
                "Material type",
                ["Cardboard", "Plastic", "Cloth", "Paper", "Glass"],
                key="listing_material"
            )

            item_condition = st.selectbox(
                "Condition",
                ["Good", "Average", "Poor"],
                key="listing_condition"
            )

            item_location = st.text_input(
                "Your location",
                placeholder="Example: Chennai"
            )

            item_quantity = st.number_input(
                "Material quantity (kg)",
                min_value=0.1,
                max_value=1000.0,
                value=1.0,
                step=0.5
            )

            submitted = st.form_submit_button(
                "Publish Material"
            )

        if submitted:

            if item_name.strip() and item_location.strip():

                st.session_state.listings.append({
                    "name": item_name.strip(),
                    "material": item_material,
                    "condition": item_condition,
                    "location": item_location.strip(),
                    "quantity": item_quantity
                })

                st.success("Material published successfully!")

            else:
                st.warning(
                    "Enter material description and location."
                )

        st.subheader("Available Materials")

        if st.session_state.listings:

            for item in st.session_state.listings:

                with st.container(border=True):

                    st.write("**" + item["name"] + "**")
                    st.write("Material:", item["material"])
                    st.write("Condition:", item["condition"])
                    st.write("Location:", item["location"])
                    st.write("Quantity:", item["quantity"], "kg")

        else:
            st.info("No materials listed yet.")

    # MATERIAL SEEKER
    with seeker_tab:

        st.subheader("Post Your Material Requirement")

        with st.form("request_form"):

            needed_name = st.text_input(
                "What do you need?",
                placeholder="Example: Cardboard for college project"
            )

            needed_material = st.selectbox(
                "Required material",
                ["Cardboard", "Plastic", "Cloth", "Paper", "Glass"],
                key="needed_material"
            )

            acceptable_condition = st.selectbox(
                "Acceptable condition",
                ["Any", "Good", "Average"],
                key="acceptable_condition"
            )

            needed_location = st.text_input(
                "Your location",
                placeholder="Example: Chennai"
            )

            request_submit = st.form_submit_button(
                "Post Requirement"
            )

        if request_submit:

            if needed_name.strip() and needed_location.strip():

                st.session_state.requests.append({
                    "name": needed_name.strip(),
                    "material": needed_material,
                    "condition": acceptable_condition,
                    "location": needed_location.strip()
                })

                st.success("Requirement posted successfully!")

            else:
                st.warning(
                    "Enter requirement and location."
                )

        st.subheader("Posted Requirements")

        if st.session_state.requests:

            for item in st.session_state.requests:

                with st.container(border=True):

                    st.write("**" + item["name"] + "**")
                    st.write("Material:", item["material"])
                    st.write("Acceptable condition:", item["condition"])
                    st.write("Location:", item["location"])

        else:
            st.info("No requirements posted yet.")

    # AUTOMATIC MATCHING
    with match_tab:

        st.subheader("Smart Material Matching")

        st.write(
            "Our matching engine compares material, "
            "condition and location."
        )

        if not st.session_state.listings:

            st.info("First, add an available material.")

        elif not st.session_state.requests:

            st.info("Next, post a material requirement.")

        else:

            for request in st.session_state.requests:

                st.markdown("---")
                st.write("### Requirement: " + request["name"])

                matches = []

                for listing in st.session_state.listings:

                    if listing["material"] != request["material"]:
                        continue

                    # Material match
                    score = 60

                    # Location match
                    if (
                        listing["location"].strip().lower()
                        == request["location"].strip().lower()
                    ):
                        score += 25

                    # Condition match
                    if request["condition"] == "Any":
                        score += 15

                    elif listing["condition"] == request["condition"]:
                        score += 15

                    elif (
                        request["condition"] == "Average"
                        and listing["condition"] == "Good"
                    ):
                        score += 10

                    matches.append((score, listing))

                matches.sort(
                    key=lambda x: x[0],
                    reverse=True
                )

                if matches:

                    for score, listing in matches:

                        with st.container(border=True):

                            st.subheader(listing["name"])

                            st.metric(
                                "Matching Score",
                                f"{score}/100"
                            )

                            st.progress(score / 100)

                            st.write(
                                "Material:",
                                listing["material"]
                            )

                            st.write(
                                "Condition:",
                                listing["condition"]
                            )

                            st.write(
                                "Location:",
                                listing["location"]
                            )

                            st.write(
                                "Quantity:",
                                listing["quantity"],
                                "kg"
                            )

                            if score >= 90:
                                st.success("Strong match!")

                            elif score >= 70:
                                st.info("Potential match.")

                            else:
                                st.warning(
                                    "Material matches, but "
                                    "location or condition differs."
                                )

                else:
                    st.warning(
                        "No matching material found for this requirement."
                    )


# --------------------------------
# TAB 3: ENVIRONMENTAL IMPACT
# --------------------------------

with tab3:

    st.header("🌍 Environmental Impact Dashboard")

    st.write(
        "Track how reusing materials helps protect our environment."
    )

    total_listings = len(st.session_state.listings)

    total_requests = len(st.session_state.requests)

    total_quantity = sum(
        item["quantity"]
        for item in st.session_state.listings
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Materials Listed",
            total_listings
        )

    with col2:
        st.metric(
            "Total Requirements",
            total_requests
        )

    with col3:
        st.metric(
            "Materials Available (kg)",
            f"{total_quantity:.1f}"
        )

    st.divider()

    st.subheader("♻️ Material Distribution")

    if st.session_state.listings:

        material_counts = {}

        for item in st.session_state.listings:

            material = item["material"]

            material_counts[material] = (
                material_counts.get(material, 0) + 1
            )

        st.bar_chart(material_counts)

    else:

        st.info(
            "Add materials in the Smart Reuse Marketplace "
            "to view environmental statistics."
        )

    st.divider()

    st.subheader("🌱 Environmental Benefits")

    st.success(
        "Reusing materials can reduce unnecessary waste "
        "and encourage sustainable living."
    )

    st.info(
        "This dashboard currently displays marketplace "
        "statistics. Verified environmental savings "
        "will require additional data."
    )

st.divider()

st.caption(
    "ReSource AI | Smart Circular Resource Platform"
)

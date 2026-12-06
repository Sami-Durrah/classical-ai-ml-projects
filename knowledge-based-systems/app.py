"""Streamlit demo for the Knowledge-Based Systems coursework.

Run:  streamlit run app.py
Tabs: RDF ontology + SPARQL, Frames with inheritance, Semantic network, OOP product KB.
"""
import contextlib
import io
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd
import streamlit as st

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

import apple_products_frames as frames  # noqa: E402
import university_ontology as kb_university  # noqa: E402

with contextlib.redirect_stdout(io.StringIO()):  # product_catalog_oop prints its catalogue on import
    import product_catalog_oop as kbs_oop  # noqa: E402

st.set_page_config(page_title="Knowledge-Based Systems", layout="wide")
# Right-to-left layout for the Arabic interface; inputs, code, tables and sliders stay left-to-right
st.markdown("""<style>
.stApp, [data-testid="stSidebar"] { direction: rtl; }
.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp li, .stApp label { text-align: right; }
.stApp input, .stApp textarea, .stApp code, .stApp pre, .stApp [data-baseweb="select"],
.stApp [data-testid="stDataFrame"], .stApp [data-testid="stTable"], .stApp [data-testid="stSlider"],
.stApp [data-testid="stFileUploaderDropzone"], .stApp [data-testid="stVegaLiteChart"], .stApp video { direction: ltr; }
[data-baseweb="tab-highlight"] { display: none; }
[data-baseweb="tab"][aria-selected="true"] { box-shadow: inset 0 -2px 0 #ff4b4b; }
</style>""", unsafe_allow_html=True)
st.title("الأنظمة القائمة على المعرفة — Knowledge-Based Systems")
st.caption("أربع طرق لتمثيل المعرفة: أنطولوجيا RDF، إطارات (Frames)، شبكة دلالية، وتمثيل كائني (OOP).")

PREFIX = "PREFIX aiu: <http://example.edu/university#>\n"
QUERIES = {
    "أعضاء الجامعة وإيميلاتهم": """SELECT ?person ?email WHERE { ?person aiu:hasEmail ?email . } ORDER BY ?person""",
    "تسجيلات الطلاب وعلاماتهم": """SELECT ?student ?course ?grade WHERE {
    ?e aiu:enrolledStudent ?student ; aiu:enrolledIn ?course ; aiu:hasGrade ?grade . } ORDER BY ?student""",
    "الدكاترة والمواد اللي بيدرّسوها": """SELECT ?doctor ?course ?credits WHERE {
    ?doctor aiu:teaches ?course . ?course aiu:hasCredits ?credits . } ORDER BY ?doctor""",
    "المشرف والقسم لكل طالب": """SELECT ?student ?supervisor ?department WHERE {
    ?student aiu:supervisedBy ?supervisor ; aiu:belongsToDepartment ?department . } ORDER BY ?student""",
    "المواد ومتطلباتها السابقة": """SELECT ?course ?prerequisite WHERE { ?course aiu:hasPrerequisite ?prerequisite . }""",
    "استدلال RDFS: كل الأشخاص (طلاب + دكاترة عبر subClassOf)": """PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?person ?type WHERE { ?person a ?type . ?type rdfs:subClassOf* aiu:Person . } ORDER BY ?type ?person""",
}


def short(v):
    s = str(v)
    return s.split("#")[-1] if "#" in s else s


tab_rdf, tab_frames, tab_net, tab_oop = st.tabs(["أنطولوجيا RDF", "Frames", "شبكة دلالية", "OOP"])

with tab_rdf:
    st.subheader("أنطولوجيا الجامعة (rdflib)")
    st.write(f"عدد الحقائق (triples) بالرسم: **{len(kb_university.g)}**")
    choice = st.selectbox("اختار استعلام جاهز", list(QUERIES))
    query = st.text_area("SPARQL (فيك تعدّله)", QUERIES[choice], height=120)
    try:
        res = kb_university.g.query(PREFIX + query)
        rows = [[short(x) for x in r] for r in res]
        st.dataframe(pd.DataFrame(rows, columns=[str(v) for v in res.vars]), use_container_width=True)
    except Exception as exc:  # show SPARQL syntax errors to the user instead of crashing
        st.error(f"خطأ بالاستعلام: {exc}")

with tab_frames:
    st.subheader("إطارات منتجات Apple مع الوراثة")
    kb = frames.KnowledgeBase()
    for fr in frames.create_product_frames() + frames.create_support_frames():
        kb.add_frame(fr)
    name = st.selectbox("الإطار", list(kb.frames))
    fr = kb.get_frame(name)
    c1, c2 = st.columns(2)
    c1.markdown("**الخانات الخاصة بالإطار**")
    c1.json(fr.slots)
    c2.markdown(f"**كل المعرفة بعد الوراثة** (الأب: `{fr.parent.name if fr.parent else '—'}`)")
    c2.json(frames.InferenceEngine.get_full_info(fr))
    slot = st.text_input("استعلم عن خانة (مثلاً warranty أو os)", "warranty")
    st.write(f"`{name}.{slot}` = **{kb.query(name, slot)}**")

with tab_net:
    st.subheader("الشبكة الدلالية لمتجر إلكتروني (networkx)")
    G = nx.DiGraph()
    products = {"Smartphone": ("Electronics", 599), "Laptop": ("Electronics", 999),
                "T-Shirt": ("Clothing", 20), "Blender": ("Home & Kitchen", 49)}
    for cat in ["Electronics", "Clothing", "Home & Kitchen"]:
        G.add_node(cat, type="Category")
    for p, (cat, price) in products.items():
        G.add_node(p, type="Product", price=price)
        G.add_edge("Company", p, relation="sells")
        G.add_edge(p, cat, relation="belongs_to")
    for cust, order, items in [("Alice", "Order1", ["Smartphone", "T-Shirt"]), ("Bob", "Order2", ["Laptop", "Blender"])]:
        G.add_edge(cust, order, relation="placed")
        for it in items:
            G.add_edge(order, it, relation="contains")
    G.add_edge("Smartphone", "Wireless", relation="has_feature")
    G.add_edge("Laptop", "4K", relation="has_feature")

    node = st.selectbox("اختار عقدة لتشوف علاقاتها", sorted(G.nodes))
    rels = [(u, d["relation"], v) for u, v, d in G.edges(data=True) if node in (u, v)]
    st.dataframe(pd.DataFrame(rels, columns=["من", "العلاقة", "إلى"]), use_container_width=True)
    fig, ax = plt.subplots(figsize=(10, 6))
    pos = nx.spring_layout(G, seed=7)
    colors = ["#f6c177" if n == node else "#9ccfd8" for n in G.nodes]
    nx.draw(G, pos, with_labels=True, node_color=colors, node_size=1600, font_size=8, arrows=True, ax=ax)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, "relation"), font_color="red", font_size=7, ax=ax)
    st.pyplot(fig)

with tab_oop:
    st.subheader("قاعدة معرفة منتجات بالوراثة الكائنية")
    rows = [{"الفئة": type(p).__name__, "المعلومات": p.display_info()} for p in kbs_oop.kb.products]
    cat = st.multiselect("الفئات", sorted({r["الفئة"] for r in rows}), default=sorted({r["الفئة"] for r in rows}))
    st.dataframe(pd.DataFrame([r for r in rows if r["الفئة"] in cat]), use_container_width=True)

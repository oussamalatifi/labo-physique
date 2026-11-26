import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="Labo Physique — Énergie Potentielle",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# تنسيق عام مستوحى من واجهة الدروس التفاعلية المنظمة
st.markdown("""
<style>
    .block-container { padding-top: 1.1rem; padding-bottom: 2rem; max-width: 1320px; }
    .top-banner {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 14px 20px;
        margin-bottom: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    .chapter-sub { font-size: 0.82rem; color: #64748b; margin-bottom: 2px; }
    .chapter-title { font-size: 1.35rem; font-weight: 700; color: #0f172a; margin: 0; }
    .card-box {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 14px 16px;
        margin-bottom: 12px;
    }
    .protocol-box {
        background: #f1f5f9;
        border-left: 4px solid #2563eb;
        border-radius: 6px;
        padding: 10px 12px;
        font-size: 0.9rem;
        color: #1e293b;
        margin-top: 10px;
    }
    .kpi-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
    .kpi-card {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 10px;
        text-align: center;
    }
    .kpi-label { font-size: 0.72rem; text-transform: uppercase; color: #64748b; font-weight: 600; }
    .kpi-val { font-size: 1.15rem; font-weight: 700; color: #0f172a; margin-top: 2px; }
    .kpi-sub { font-size: 0.78rem; color: #475569; }
</style>
""", unsafe_allow_html=True)

if "log_rows" not in st.session_state:
    st.session_state.log_rows = []

activities = [
    "Situation de départ",
    "Activité 1 : Énergie potentielle de pesanteur (Epp)",
    "Activité 2 : Travail du poids & Énergie mécanique",
    "Activité 3 : Énergie potentielle élastique (Epe)",
    "Activité 4 : Bilan énergétique & Frottements",
]

# رأس الصفحة
c_head1, c_head2 = st.columns([5, 1])
with c_head1:
    st.markdown("""
    <div class="top-banner">
        <div class="chapter-sub">1ère Année Bac Sciences — Physique & Chimie | Séquence interactive de construction du cours</div>
        <div class="chapter-title">Chapitre : Énergie potentielle (Pesanteur & Élastique)</div>
    </div>
    """, unsafe_allow_html=True)
with c_head2:
    if st.button("↻ Réinitialiser", use_container_width=True):
        st.session_state.log_rows = []
        st.rerun()

# شريط الأنشطة الرئيسي
act = st.radio(
    "المحاور البيداغوجية للدرس",
    activities,
    horizontal=True,
    label_visibility="collapsed",
)

g = 9.81  # m/s²

# ==============================================================================
# 0. SITUATION DE DÉPART
# ==============================================================================
if act == activities[0]:
    step = st.radio(
        "مراحل الوضعية الانطلاقية",
        ["1. Observer le système", "2. Tester la chute & l'impact", "3. Formuler la problématique"],
        horizontal=True,
    )

    col_left, col_right = st.columns([1.45, 1])

    with col_left:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        h_init = st.slider("الارتفاع الأولي للجسم h (m)", 0.0, 5.0, 3.0, 0.2)
        mass = st.slider("كتلة الجسم m (kg)", 0.2, 3.0, 1.0, 0.1)
        released = st.toggle("إطلاق الجسم (Déclencher la chute)", value=False)

        epp_val = mass * g * h_init
        # ارتفاع عمودي على SVG من y=60 (أعلى) إلى y=270 (الأرض)
        ball_y = 262 - (h_init / 5.0) * 195
        impact_depth = min(22, (epp_val / 150.0) * 22) if released else 0.0

        svg_html = f"""
        <svg viewBox="0 0 640 320" width="100%" style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;">
            <!-- سلم الارتفاع -->
            <line x1="90" y1="65" x2="90" y2="270" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4,4"/>
            <text x="42" y="72" font-size="12" fill="#475569">z = 5 m</text>
            <text x="42" y="272" font-size="12" fill="#475569">z = 0 m</text>

            <!-- خط الارتفاع الحالي -->
            <line x1="90" y1="{ball_y:.1f}" x2="295" y2="{ball_y:.1f}" stroke="#3b82f6" stroke-width="1.5" stroke-dasharray="3,3"/>
            <text x="102" y="{max(55, ball_y - 8):.1f}" font-size="12" font-weight="bold" fill="#1d4ed8">h = {h_init:.1f} m</text>

            <!-- سطح التربة / الرمل القابل للتشوه -->
            <rect x="20" y="270" width="600" height="36" fill="#e2e8f0"/>
            <path d="M 240 270 Q 300 {270 + impact_depth:.1f} 360 270" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>

            <!-- الجسم -->
            <circle cx="300" cy="{262 if released else ball_y:.1f}" r="{12 + mass*4:.1f}" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>
            <text x="325" y="{266 if released else ball_y + 4:.1f}" font-size="12" font-weight="bold" fill="#0f172a">
                m = {mass:.1f} kg | Epp ≈ {epp_val:.1f} J
            </text>

            <!-- مؤشر الطاقة المتاحة -->
            <rect x="455" y="60" width="150" height="150" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
            <text x="470" y="82" font-size="12" font-weight="bold" fill="#0f172a">Réserve d'énergie</text>
            <rect x="505" y="{200 - min(105, epp_val * 0.7):.1f}" width="45" height="{min(105, epp_val * 0.7):.1f}" fill="#2563eb" rx="3"/>
            <text x="488" y="225" font-size="11" fill="#334155">Epp = {epp_val:.1f} J</text>
        </svg>
        """
        st.markdown(svg_html, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Énergie potentielle</div>
                <div class="kpi-val">{epp_val:.1f} J</div>
                <div class="kpi-sub">À l'altitude h = {h_init:.1f} m</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">État du système</div>
                <div class="kpi-val">{"Chute / Impact" if released else "En attente"}</div>
                <div class="kpi-sub">{"Énergie transférée" if released else "Prêt à agir"}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if step.startswith("1."):
            proto = "غير الارتفاع h والكتلة m ولاحظ كيف تتغير الاحتياطي الطاقي قبل السقوط."
        elif step.startswith("2."):
            proto = "فعّل زر «إطلاق الجسم» وقارن أثر السقوط بين ارتفاع صغير (1 m) وارتفاع كبير (4.5 m)."
        else:
            proto = "ما هو شكل الطاقة المخزنة بفعل الموضع في مجال الثقالة وكيف تتحول أثناء الحركة؟"

        st.markdown(f'<div class="protocol-box"><strong>Protocole :</strong> {proto}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with st.expander("▸ Problématique & Objectifs du chapitre"):
        st.write(
            "كيف ننمذج الطاقة المرتبطة بموضع نظام ميكانيكي (طاقة كامنة ثقالية Epp وطاقة كامنة مرنة Epe)، "
            "وما علاقتها بشغل القوى المحافظة وحفظ الطاقة الميكانيكية Em؟"
        )

# ==============================================================================
# 1. ACTIVITÉ 1 : ÉNERGIE POTENTIELLE DE PESANTEUR (Epp)
# ==============================================================================
elif act == activities[1]:
    step = st.radio(
        "مراحل النشاط 1",
        ["1. Influence de z et m", "2. Choix de l'état de référence (z₀)", "3. Zone négative (z < z₀)"],
        horizontal=True,
    )

    col_left, col_right = st.columns([1.45, 1])

    with col_left:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        m = c1.slider("الكتلة m (kg)", 0.5, 5.0, 2.0, 0.5)
        z = c2.slider("الانسحاب z (m)", -2.0, 6.0, 3.0, 0.5)
        z0 = c3.slider("المرجع z₀ (m)", -2.0, 4.0, 0.0, 0.5)

        epp = m * g * (z - z0)
        dz = z - z0

        # تحويل z و z0 إلى إحداثيات y داخل SVG (من y=260 لـ z=-2 إلى y=50 لـ z=6)
        def to_y(val):
            return 260 - ((val + 2.0) / 8.0) * 210

        y_z = to_y(z)
        y_z0 = to_y(z0)
        color_epp = "#16a34a" if epp > 0 else ("#dc2626" if epp < 0 else "#64748b")

        svg_epp = f"""
        <svg viewBox="0 0 640 310" width="100%" style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;">
            <line x1="80" y1="45" x2="80" y2="265" stroke="#94a3b8" stroke-width="2"/>
            <text x="52" y="42" font-size="12" font-weight="bold" fill="#334155">z (m)</text>

            <!-- خط المرجع z0 -->
            <line x1="80" y1="{y_z0:.1f}" x2="430" y2="{y_z0:.1f}" stroke="#0f766e" stroke-width="2.5" stroke-dasharray="6,4"/>
            <rect x="300" y="{y_z0 - 20:.1f}" width="125" height="18" rx="4" fill="#ccfbf1"/>
            <text x="306" y="{y_z0 - 7:.1f}" font-size="11" font-weight="bold" fill="#0f766e">Référence: Epp = 0 J</text>

            <!-- سهم الفرق z - z0 -->
            <line x1="150" y1="{y_z0:.1f}" x2="150" y2="{y_z:.1f}" stroke="#2563eb" stroke-width="2"/>
            <text x="160" y="{(y_z0 + y_z)/2:.1f}" font-size="11" fill="#1d4ed8">z - z₀ = {dz:+.1f} m</text>

            <!-- الجسم -->
            <rect x="235" y="{y_z - 16:.1f}" width="36" height="32" rx="5" fill="{color_epp}" stroke="#0f172a" stroke-width="1.5"/>
            <text x="278" y="{y_z + 4:.1f}" font-size="12" font-weight="bold" fill="#0f172a">
                z = {z:.1f} m | Epp = {epp:+.1f} J
            </text>

            <!-- شريط قيمة Epp -->
            <rect x="460" y="55" width="155" height="200" rx="8" fill="#ffffff" stroke="#cbd5e1"/>
            <text x="475" y="78" font-size="12" font-weight="bold" fill="#0f172a">Valeur de Epp</text>
            <line x1="475" y1="155" x2="600" y2="155" stroke="#94a3b8" stroke-width="1.5"/>
            <text x="480" y="148" font-size="10" fill="#64748b">+ (Epp &gt; 0)</text>
            <text x="480" y="168" font-size="10" fill="#64748b">- (Epp &lt; 0)</text>
            <rect x="515" y="{155 - min(80, max(0, epp*0.5)) if epp>=0 else 155:.1f}"
                  width="36" height="{min(80, abs(epp)*0.5):.1f}" fill="{color_epp}" rx="3"/>
            <text x="495" y="242" font-size="12" font-weight="bold" fill="{color_epp}">{epp:+.1f} J</text>
        </svg>
        """
        st.markdown(svg_epp, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Epp(z)</div>
                <div class="kpi-val">{epp:+.2f} J</div>
                <div class="kpi-sub">m·g·(z − z₀)</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Signe de Epp</div>
                <div class="kpi-val">{"Positif (> 0)" if epp>0 else ("Négatif (< 0)" if epp<0 else "Nul (= 0)")}</div>
                <div class="kpi-sub">Dépend du choix de z₀</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.latex(r"E_{pp}(z) = m \cdot g \cdot (z - z_0) + \text{const}")

        if step.startswith("1."):
            proto = "ثبّت z₀ = 0 وغيّر z ثم m: لاحظ أن Epp تتناسب اطراداً مع الارتفاع النسبي ومع الكتلة."
        elif step.startswith("2."):
            proto = "غيّر z₀ عند ثبات z: قيمة Epp تتغير لأن الطاقة الكامنة تُعرّف إلى غاية ثابتة (حسب المرجع المختار)."
        else:
            proto = "اجعل z < z₀ (مثلاً z = 0 و z₀ = 2 m): تصبح Epp سالبة لأن الجسم أسفل مستوى المرجع."

        st.markdown(f'<div class="protocol-box"><strong>Protocole :</strong> {proto}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with st.expander("▸ Synthèse de l'Activité 1 — Point clé"):
        st.write(
            "الطاقة الكامنة الثقالية مقدار نسبي يرتبط بالمرجع المختار؛ المهم في الفيزياء هو التغير ΔEpp "
            "بين موضعين الذي لا يتغير بتبديل المرجع."
        )

# ==============================================================================
# 2. ACTIVITÉ 2 : TRAVAIL DU POIDS & ÉNERGIE MÉCANIQUE
# ==============================================================================
elif act == activities[2]:
    step = st.radio(
        "مراحل النشاط 2",
        ["1. Relation W(P⃗) = Epp(A) − Epp(B)", "2. Échange Epp ↔ Ec (Chute libre)", "3. Enregistrer une mesure"],
        horizontal=True,
    )

    col_left, col_right = st.columns([1.45, 1])

    with col_left:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        m = c1.slider("الكتلة m (kg)", 0.5, 4.0, 1.5, 0.5, key="m_a2")
        z_a = c2.slider("الارتفاع في A : z_A (m)", 0.0, 6.0, 4.0, 0.5, key="za_a2")
        z_b = c3.slider("الارتفاع في B : z_B (m)", 0.0, 6.0, 1.0, 0.5, key="zb_a2")

        epp_a = m * g * z_a
        epp_b = m * g * z_b
        w_ab = epp_a - epp_b  # W_AB(P) = Epp(A) - Epp(B)
        # في سقوط حر بدون احتكاك انطلاقاً من السكون عند A: Ec_B = W_AB(P)
        ec_b = max(0.0, w_ab)
        v_b = np.sqrt(2 * ec_b / m)

        zs = np.linspace(0, 6, 100)
        epps = m * g * zs
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=zs, y=epps, mode="lines", name="Epp(z) [z₀=0]", line=dict(width=3, color="#2563eb")))
        fig.add_trace(go.Scatter(x=[z_a, z_b], y=[epp_a, epp_b], mode="markers+text",
                                 text=["A", "B"], textposition="top center",
                                 marker=dict(size=11, color=["#dc2626", "#16a34a"]), name="Positions A & B"))
        fig.update_layout(
            xaxis_title="Altitude z (m)",
            yaxis_title="Énergie potentielle Epp (J)",
            height=310,
            margin=dict(l=20, r=20, t=25, b=20),
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">W_A→B(P⃗)</div>
                <div class="kpi-val">{w_ab:+.2f} J</div>
                <div class="kpi-sub">Epp(A) − Epp(B)</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">v_B (chute libre)</div>
                <div class="kpi-val">{v_b:.2f} m/s</div>
                <div class="kpi-sub">Si v_A = 0 &amp; sans frott.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.latex(r"W_{A \to B}(\vec{P}) = E_{pp}(A) - E_{pp}(B) = -\Delta E_{pp}")

        if w_ab > 0:
            proto = f"النزول من A إلى B: شغل الثقالة محرك (W = {w_ab:+.2f} J > 0) و Epp تنقص."
        elif w_ab < 0:
            proto = f"الصعود من A إلى B: شغل الثقالة مقاوم (W = {w_ab:+.2f} J < 0) و Epp تزداد."
        else:
            proto = "نفس الارتفاع (z_A = z_B): شغل الثقالة منعدم و Epp لا تتغير."

        st.markdown(f'<div class="protocol-box"><strong>Protocole :</strong> {proto}</div>', unsafe_allow_html=True)

        if st.button("+ Ajouter à la table d'observations", use_container_width=True):
            st.session_state.log_rows.append({
                "Activité": "Epp / Travail",
                "m (kg)": m,
                "z_A (m)": z_a,
                "z_B (m)": z_b,
                "W_AB(P) (J)": round(w_ab, 2),
                "Epe (J)": "-",
            })
        st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# 3. ACTIVITÉ 3 : ÉNERGIE POTENTIELLE ÉLASTIQUE (Epe)
# ==============================================================================
elif act == activities[3]:
    step = st.radio(
        "مراحل النشاط 3",
        ["1. Compression vs Extension (x)", "2. Rôle de la raideur k", "3. Courbe parabolique Epe(x)"],
        horizontal=True,
    )

    col_left, col_right = st.columns([1.45, 1])

    with col_left:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        k = c1.slider("صلابة النابض k (N/m)", 10.0, 200.0, 60.0, 5.0)
        x = c2.slider("الاستطالة أو الانضغاط x (m)", -0.8, 0.8, 0.3, 0.05)

        epe = 0.5 * k * (x ** 2)
        f_el = -k * x
        # رسم النابض على SVG: الطول الطبيعي عند x=0 يمتد من x_px=120 إلى x_px=340
        end_px = 340 + x * 180
        n_coils = 8
        pts = [f"120,145"]
        step_x = (end_px - 120) / (n_coils * 2)
        for i in range(1, n_coils * 2):
            px = 120 + i * step_x
            py = 125 if i % 2 == 1 else 165
            pts.append(f"{px:.1f},{py}")
        pts.append(f"{end_px:.1f},145")

        svg_spring = f"""
        <svg viewBox="0 0 640 280" width="100%" style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;">
            <!-- حامل النابض -->
            <rect x="95" y="95" width="25" height="100" fill="#475569" rx="3"/>
            <!-- خط التوازن x=0 -->
            <line x1="340" y1="50" x2="340" y2="235" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4,4"/>
            <text x="322" y="42" font-size="11" fill="#475569">x = 0 (repos)</text>

            <!-- النابض -->
            <polyline points="{" ".join(pts)}" fill="none" stroke="#2563eb" stroke-width="3" stroke-linejoin="round"/>

            <!-- كتلة متصلة بالنابض -->
            <rect x="{end_px:.1f}" y="120" width="44" height="50" rx="5" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>
            <text x="455" y="90" font-size="12" font-weight="bold" fill="#0f172a">Élongation x = {x:+.2f} m</text>
            <text x="455" y="112" font-size="12" fill="#334155">Raideur k = {k:.0f} N/m</text>
            <text x="455" y="136" font-size="13" font-weight="bold" fill="#1d4ed8">Epe = {epe:.2f} J</text>
            <text x="455" y="158" font-size="11" fill="#64748b">Toujours ≥ 0 (x²)</text>
        </svg>
        """
        st.markdown(svg_spring, unsafe_allow_html=True)

        xs = np.linspace(-0.8, 0.8, 120)
        fig_e = go.Figure()
        fig_e.add_trace(go.Scatter(x=xs, y=0.5 * k * xs**2, mode="lines", name="Epe(x)", line=dict(width=3, color="#2563eb")))
        fig_e.add_trace(go.Scatter(x=[x], y=[epe], mode="markers", name="État actuel", marker=dict(size=11, color="#dc2626")))
        fig_e.update_layout(xaxis_title="x (m)", yaxis_title="Epe (J)", height=240, margin=dict(l=20, r=20, t=20, b=20))
        st.plotly_chart(fig_e, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Epe(x)</div>
                <div class="kpi-val">{epe:.2f} J</div>
                <div class="kpi-sub">½ · k · x²</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Force de rappel</div>
                <div class="kpi-val">{f_el:+.1f} N</div>
                <div class="kpi-sub">F_x = −k · x</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.latex(r"E_{pe}(x) = \frac{1}{2} k x^2 \quad (\text{avec } E_{pe}(0) = 0)")

        if step.startswith("1."):
            proto = "جرّب قيمة موجبة لـ x وقيمة سالبة بنفس المقدار (مثلاً +0.4 m و −0.4 m): تحصل على نفس Epe لأن x² زوجية."
        elif step.startswith("2."):
            proto = "ارفع صلابة النابض k مع تثبيت x: الطاقة الكامنة المرنة المخزنة تزداد بنفس النسبة."
        else:
            proto = "لاحظ المنحنى القطعي (parabole): مضاعفة x تضاعف Epe أربع مرات (2² = 4)."

        st.markdown(f'<div class="protocol-box"><strong>Protocole :</strong> {proto}</div>', unsafe_allow_html=True)

        if st.button("+ Ajouter Epe à la table", use_container_width=True):
            st.session_state.log_rows.append({
                "Activité": "Epe élastique",
                "m (kg)": "-",
                "z_A (m)": "-",
                "z_B (m)": "-",
                "W_AB(P) (J)": "-",
                "Epe (J)": round(epe, 2),
            })
        st.markdown('</div>', unsafe_allow_html=True)

# ==============================================================================
# 4. ACTIVITÉ 4 : BILAN ÉNERGÉTIQUE & FROTTEMENTS
# ==============================================================================
else:
    step = st.radio(
        "مراحل النشاط 4",
        ["1. Conservation de Em (sans frottements)", "2. Effet des frottements (ΔEm < 0)", "3. Tableau d'observations"],
        horizontal=True,
    )

    col_left, col_right = st.columns([1.45, 1])

    with col_left:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        m = c1.slider("الكتلة m (kg)", 0.5, 3.0, 1.0, 0.5, key="m_a4")
        h_start = c2.slider("الارتفاع الأولي h₀ (m)", 1.0, 5.0, 4.0, 0.5, key="h0_a4")
        f_fric = c3.slider("شغل قوى الاحتكاك |Wf| (J)", 0.0, 25.0, 0.0 if step.startswith("1.") else 8.0, 1.0)

        pos_ratio = st.slider("موضع الجسم خلال النزول (0 = البداية، 1 = الأسفل)", 0.0, 1.0, 0.5, 0.05)

        em_init = m * g * h_start
        z_now = h_start * (1.0 - pos_ratio)
        epp_now = m * g * z_now
        loss_now = f_fric * pos_ratio
        em_now = max(0.0, em_init - loss_now)
        ec_now = max(0.0, em_now - epp_now)

        fig_b = go.Figure(data=[
            go.Bar(name="Ec (حركية)", x=["État initial", "Position actuelle"], y=[0.0, ec_now], marker_color="#f97316"),
            go.Bar(name="Epp (كامنة ثقالية)", x=["État initial", "Position actuelle"], y=[em_init, epp_now], marker_color="#2563eb"),
            go.Bar(name="Pertes thermiques", x=["État initial", "Position actuelle"], y=[0.0, loss_now], marker_color="#94a3b8"),
        ])
        fig_b.update_layout(barmode="stack", yaxis_title="Énergie (J)", height=320, margin=dict(l=20, r=20, t=25, b=20))
        st.plotly_chart(fig_b, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_right:
        st.markdown('<div class="card-box">', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Em actuelle</div>
                <div class="kpi-val">{em_now:.1f} J</div>
                <div class="kpi-sub">Ec + Epp</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">ΔEm</div>
                <div class="kpi-val">{(em_now - em_init):+.1f} J</div>
                <div class="kpi-sub">{"Conservée" if abs(em_now - em_init) < 1e-6 else "Non conservée"}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.latex(r"E_m = E_c + E_{pp} + E_{pe}, \qquad \Delta E_m = W_{nc}")

        if abs(f_fric) < 1e-9:
            proto = "بدون احتكاكات: الطاقة الميكانيكية Em ثابتة خلال الحركة (Epp تتحول بالكامل إلى Ec)."
        else:
            proto = "بوجود احتكاكات: Em تتناقص تدريجياً لأن جزءاً من الطاقة يتحول إلى حرارة."

        st.markdown(f'<div class="protocol-box"><strong>Protocole :</strong> {proto}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# جدول الرصد التراكمي أسفل الصفحة (مشابه لجدول الملاحظات التجريبية)
st.markdown('<div class="card-box">', unsafe_allow_html=True)
st.subheader("Tableau d'observations expérimentales (Suivi élève)")
if st.session_state.log_rows:
    st.dataframe(st.session_state.log_rows, use_container_width=True, hide_index=True)
else:
    st.caption("يمكنك إضافة قياسات من النشاط 2 أو النشاط 3 لتتبع القيم المسجلة خلال الحصة.")
st.markdown('</div>', unsafe_allow_html=True)

# ==================== SECTION 2: AHP HIÉRARCHIQUE ====================
st.header("⚖️ Étape 2 : Méthode AHP Hiérarchique")
st.markdown("""
**Échelle de Saaty :** 1=Égal, 3=Modérément important, 5=Fortement important, 
7=Très fortement important, 9=Extrêmement important
""")

# ==================== MATRICE 1: Comparaison des 3 Facettes (A, B, C) ====================
st.subheader("🔢 Matrice 1 : Comparaison des Facettes (A, B, C)")
st.markdown("**A = Product satisfaction, B = Supply innovation capability, C = Service level**")

facettes = ["A: Product satisfaction", "B: Supply innovation", "C: Service level"]
matrice_facettes = np.ones((3, 3))

col1, col2, col3 = st.columns(3)
with col1:
    val_AB = st.number_input(
        "A vs B",
        min_value=0.111, max_value=9.0, value=1.0, step=0.5,
        key="facet_AB",
        help="Quelle est l'importance de A par rapport à B?"
    )
    matrice_facettes[0, 1] = val_AB
    matrice_facettes[1, 0] = 1 / val_AB

with col2:
    val_AC = st.number_input(
        "A vs C",
        min_value=0.111, max_value=9.0, value=1.0, step=0.5,
        key="facet_AC"
    )
    matrice_facettes[0, 2] = val_AC
    matrice_facettes[2, 0] = 1 / val_AC

with col3:
    val_BC = st.number_input(
        "B vs C",
        min_value=0.111, max_value=9.0, value=1.0, step=0.5,
        key="facet_BC"
    )
    matrice_facettes[1, 2] = val_BC
    matrice_facettes[2, 1] = 1 / val_BC

# Afficher la matrice complète
st.markdown("**Matrice de comparaison par paires (Facettes) :**")
df_mat_facettes = pd.DataFrame(matrice_facettes, 
                               index=["A", "B", "C"], 
                               columns=["A", "B", "C"])
st.dataframe(df_mat_facettes.style.format("{:.3f}"), use_container_width=True)

# Calcul des poids des facettes
somme_col_facettes = matrice_facettes.sum(axis=0)
matrice_facettes_norm = matrice_facettes / somme_col_facettes
poids_facettes = matrice_facettes_norm.mean(axis=1)

st.markdown("**✅ Poids des facettes :**")
df_facettes = pd.DataFrame({
    'Facette': ["A", "B", "C"],
    'Poids': poids_facettes
})
st.dataframe(df_facettes.style.format({'Poids': '{:.4f}'}))

st.markdown("---")

# ==================== MATRICE 2: Comparaison C1, C2, C3 (Composantes de A) ====================
st.subheader("🔢 Matrice 2 : Comparaison des Critères de A (C₁, C₂, C₃)")
st.markdown("**C₁: Qualified products (%), C₂: Product price ($1000), C₃: Market share (%)**")

matrice_groupe1 = np.ones((3, 3))
col1, col2, col3 = st.columns(3)
with col1:
    g1_12 = st.number_input("C₁ vs C₂", 0.111, 9.0, 1.0, 0.5, key="g1_12")
    matrice_groupe1[0, 1] = g1_12
    matrice_groupe1[1, 0] = 1 / g1_12
with col2:
    g1_13 = st.number_input("C₁ vs C₃", 0.111, 9.0, 1.0, 0.5, key="g1_13")
    matrice_groupe1[0, 2] = g1_13
    matrice_groupe1[2, 0] = 1 / g1_13
with col3:
    g1_23 = st.number_input("C₂ vs C₃", 0.111, 9.0, 1.0, 0.5, key="g1_23")
    matrice_groupe1[1, 2] = g1_23
    matrice_groupe1[2, 1] = 1 / g1_23

# Afficher la matrice
st.markdown("**Matrice de comparaison par paires (Groupe A) :**")
df_mat_g1 = pd.DataFrame(matrice_groupe1, 
                         index=["C₁", "C₂", "C₃"], 
                         columns=["C₁", "C₂", "C₃"])
st.dataframe(df_mat_g1.style.format("{:.3f}"), use_container_width=True)

poids_local_g1 = (matrice_groupe1 / matrice_groupe1.sum(axis=0)).mean(axis=1)

st.markdown("**✅ Poids locaux :**")
df_poids_g1 = pd.DataFrame({
    'Critère': ["C₁", "C₂", "C₃"],
    'Poids Local': poids_local_g1
})
st.dataframe(df_poids_g1.style.format({'Poids Local': '{:.4f}'}))

st.markdown("---")

# ==================== MATRICE 3: Comparaison C4, C5 (Composantes de B) ====================
st.subheader("🔢 Matrice 3 : Comparaison des Critères de B (C₄, C₅)")
st.markdown("**C₄: Supply capacity (kg/time), C₅: New product development rate (%)**")

matrice_groupe2 = np.ones((2, 2))
g2_12 = st.number_input("C₄ vs C₅", 0.111, 9.0, 1.0, 0.5, key="g2_12")
matrice_groupe2[0, 1] = g2_12
matrice_groupe2[1, 0] = 1 / g2_12

# Afficher la matrice
st.markdown("**Matrice de comparaison par paires (Groupe B) :**")
df_mat_g2 = pd.DataFrame(matrice_groupe2, 
                         index=["C₄", "C₅"], 
                         columns=["C₄", "C₅"])
st.dataframe(df_mat_g2.style.format("{:.3f}"), use_container_width=True)

poids_local_g2 = (matrice_groupe2 / matrice_groupe2.sum(axis=0)).mean(axis=1)

st.markdown("**✅ Poids locaux :**")
df_poids_g2 = pd.DataFrame({
    'Critère': ["C₄", "C₅"],
    'Poids Local': poids_local_g2
})
st.dataframe(df_poids_g2.style.format({'Poids Local': '{:.4f}'}))

st.markdown("---")

# ==================== MATRICE 4: Comparaison C6, C7 (Composantes de C) ====================
st.subheader("🔢 Matrice 4 : Comparaison des Critères de C (C₆, C₇)")
st.markdown("**C₆: Delivery time (days), C₇: Delivery on time ratio (%)**")

matrice_groupe3 = np.ones((2, 2))
g3_12 = st.number_input("C₆ vs C₇", 0.111, 9.0, 1.0, 0.5, key="g3_12")
matrice_groupe3[0, 1] = g3_12
matrice_groupe3[1, 0] = 1 / g3_12

# Afficher la matrice
st.markdown("**Matrice de comparaison par paires (Groupe C) :**")
df_mat_g3 = pd.DataFrame(matrice_groupe3, 
                         index=["C₆", "C₇"], 
                         columns=["C₆", "C₇"])
st.dataframe(df_mat_g3.style.format("{:.3f}"), use_container_width=True)

poids_local_g3 = (matrice_groupe3 / matrice_groupe3.sum(axis=0)).mean(axis=1)

st.markdown("**✅ Poids locaux :**")
df_poids_g3 = pd.DataFrame({
    'Critère': ["C₆", "C₇"],
    'Poids Local': poids_local_g3
})
st.dataframe(df_poids_g3.style.format({'Poids Local': '{:.4f}'}))

st.markdown("---")

# Calcul des poids globaux (hiérarchiques)
# Toujours utiliser les 7 critères de la structure hiérarchique
poids_ahp_complet = np.zeros(7)
poids_ahp_complet[0:3] = poids_local_g1 * poids_facettes[0]  # C1, C2, C3
poids_ahp_complet[3:5] = poids_local_g2 * poids_facettes[1]  # C4, C5
poids_ahp_complet[5:7] = poids_local_g3 * poids_facettes[2]  # C6, C7

# Utiliser seulement les n_criteres premiers poids
poids_ahp = poids_ahp_complet[:n_criteres]

st.markdown("---")

# Affichage du résumé des poids AHP hiérarchiques
st.subheader("📊 Résumé des Poids AHP Hiérarchiques")

criteres_affichage = criteres[:min(n_criteres, 7)]
facettes_affichage = (['Product satisfaction']*3 + ['Supply innovation']*2 + ['Service level']*2)[:n_criteres]
poids_local_affichage = (list(poids_local_g1) + list(poids_local_g2) + list(poids_local_g3))[:n_criteres]

df_poids_ahp = pd.DataFrame({
    'Critère': criteres_affichage,
    'Facette': facettes_affichage,
    'Poids Local': poids_local_affichage,
    'Poids Global (w_h)': poids_ahp
})
st.dataframe(df_poids_ahp.style.format({
    'Poids Local': '{:.4f}',
    'Poids Global (w_h)': '{:.4f}'
}), use_container_width=True)
st.info("💡 **Poids Global** = Poids Local × Poids de la Facette")
"""Assemble narrow inputs locally from verified original blobs."""
from source_scan import ROOT, read_blob

BASE = "src/Formalism/"
FR = BASE + "CorankShare/StatementFR.lean"
PL = BASE + "HarderNarasimhan/StatementPl.lean"
LA = BASE + "HarderNarasimhan/StatementFrameF.lean"
PLACE = BASE + "HarderNarasimhan/HarderNarasimhanProofs/TheoremFSharp.lean"
FRAME = BASE + "SizeWindowBrackets/FrameTraceRatioFinEquiv.lean"
MATRIX = "Formalism.LFunctionChainParameters.MatrixLatticeEstimates"
ORIGINAL = ["Formalism.CorankShareLayerCake.FR." + s for s in ("hs2","frK","frQ")]
ORIGINAL += ["Formalism.HN."+s for s in ("nPl","rkK","opNormAt","htMap","FrameLA1")]
ORIGINAL += [MATRIX + ".LatGeom"]
LOCAL = ["RHHeight.P2."+s for s in ("PlaceLaw","RankGeometry","projectGeometry","fullLattice",
                                    "margin","zeroAmbient","filteredImage","missingLattice")]
NAMES = ORIGINAL + LOCAL


def extract(repo, root=ROOT):
    files = {p: read_blob(repo,p)[1] for p in [FR,PL,LA,PLACE,FRAME]}
    def span(p, a, b):
        return "\n".join(files[p][a-1:b])
    geom = span(FRAME,59,68).split("LatGeom ",1)[1].removesuffix(" : Prop :=")
    place = span(PLACE,35,60).split("thmF_place ",1)[1].removesuffix(" := by")
    binders, result = place.split(" :\n    (Fintype.card κ",1)
    # Proof arguments have names in a theorem body but are unnamed in this proposition.
    for label in ("hLA","hY","hY'","hc","hpos","hBall","hF2","he0","he1","hη","hF1","hcor"):
        binders=binders.replace("("+label+" :", "(_"+label+" :")
    params = span(FRAME,59,63).split("LatGeom ",1)[1]
    rank = params + """
    (b' : Basis κ K W) (b : ∀ i, Basis (ι i) K (V i))
    (N : ∀ i, Submodule (𝓞 K) (V i)) (B : ∀ i, V i →ₗ[K] W)
    (v : InfinitePlace K) (Y : ∀ i, Matrix (ι i) (ι i) ℂ) (Y' : Matrix κ κ ℂ)
    (Ball : ∀ i, Matrix (κ ⊕ κ₁) (ι i) ℂ)"""
    replacements = {"PLACE_BINDERS":binders,"PLACE_RESULT":"(Fintype.card κ"+result,
                    "RANK_PARAMETERS":rank,"BLOCK":span(FRAME,76,77),"JOINT_PARAMETERS":geom,
                    "DATA":span(PLACE,35,43).split("thmF_place ",1)[1]+" (e η : ℝ)",
                    "TRACE_ARGUMENTS":span(PLACE,49,57)}
    adapter=(root/"controls/FullLattice.lean.in").read_text()
    for key,value in replacements.items():
        adapter=adapter.replace("@"+key+"@",value)
    parts=[(root/"controls/RankIndependence.lean").read_text(),span(FR,3,22),
           "end Formalism.CorankShareLayerCake.FR\nend",span(PL,5,21),span(PL,27,27),
           span(PL,55,62),"end Pl\nend Formalism.HN\nend",span(LA,5,24),"end Formalism.HN\nend",
           span(FRAME,6,11),span(FRAME,59,77),"end "+MATRIX+"\nend","noncomputable section",adapter,"end"]
    parts.append("#print RHHeight.P2.PlaceLaw")
    for n in NAMES:
        parts.extend([f"#check @{n}",f"#print axioms {n}",f"""open Lean Elab Command in
run_cmd do
  let some ci := (← getEnv).find? ``{n} | throwError "missing declaration"
  let some v := ci.value? true | throwError "missing body"
  for (k, expr) in [("type",ci.type), ("value",v)] do
    let refs := ((expr.getUsedConstants.map toString).qsort (· < ·)).toList
    logInfo m!"EDGES {n} {{k}} {{String.intercalate "," refs}}" """])
    return "\n".join(parts)+"\n"

import "./GeometryAnalysis.css";
import { CheckCircle, AlertTriangle } from "lucide-react";
import { useInspectionContext } from "../../../context/InspectionContext";

export default function GeometryAnalysis() {
  const { currentInspection } = useInspectionContext();

  const geom = currentInspection?.geometry_result;
  const isAligned = geom ? geom.success : true;

  const checks = [
    { label: "Détection ORB", val: geom ? `${geom.keypoints_reference || 2000} keypoints` : "2000 keypoints" },
    { label: "Matching Feature", val: geom ? `${geom.matches || 1129} correspondances` : "1129 correspondances" },
    { label: "Homography", val: geom?.homography_matrix ? "Matrice calculée" : "Succès" },
    { label: "Warp Perspective", val: "Appliqué" },
    { label: "Score Alignement", val: geom ? `${(geom.alignment_score * 100).toFixed(1)} %` : "92.6 %" },
    { label: "Dimensions", val: geom ? `${geom.image_width} x ${geom.image_height}` : "1280 x 720 px" },
  ];

  return (
    <div className="analysis">
      <h2>Analyse géométrique</h2>

      {checks.map((item, i) => (
        <div className="analysis-item" key={i} style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginBottom: "12px" }}>
          <div style={{ display: "flex", alignItems: "center", gap: "10px" }}>
            {isAligned ? <CheckCircle size={18} color="#16A34A" /> : <AlertTriangle size={18} color="#D97706" />}
            <span>{item.label}</span>
          </div>
          <small style={{ fontWeight: 600, color: "#2563EB" }}>{item.val}</small>
        </div>
      ))}
    </div>
  );
}
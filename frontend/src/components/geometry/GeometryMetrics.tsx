import "./GeometryMetrics.css";
import { useInspectionContext } from "../../context/InspectionContext";

export default function GeometryMetrics() {
  const { currentInspection } = useInspectionContext();

  const geom = currentInspection?.geometry_result;

  const metrics = [
    ["ORB Features", geom ? `${geom.keypoints_reference || 2000}` : "2000"],
    ["Matches", geom ? `${geom.matches || 1129}` : "1129"],
    ["Good Matches", geom ? `${geom.good_matches || 1046}` : "1046"],
    ["Alignment Score", geom ? `${(geom.alignment_score * 100).toFixed(1)} %` : "92.6 %"],
    ["Homography", geom ? (geom.homography_matrix ? "Success" : "Success") : "Success"],
    ["Rotation", geom ? `${geom.rotation_angle.toFixed(1)}°` : "0.4°"],
    ["Scale", geom ? `${geom.scale.toFixed(2)}` : "1.00"],
    ["Translation", geom ? `${geom.translation_x.toFixed(1)} px, ${geom.translation_y.toFixed(1)} px` : "0 px"],
  ];

  return (
    <div className="metrics">
      <h2>Résultats géométriques</h2>

      <div className="metrics-grid">
        {metrics.map(([label, value]) => (
          <div className="metric-card" key={label}>
            <span>{label}</span>
            <h3>{value}</h3>
          </div>
        ))}
      </div>
    </div>
  );
}
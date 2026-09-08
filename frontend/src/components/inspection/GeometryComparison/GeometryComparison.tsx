import "./GeometryComparison.css";
import { useInspectionContext } from "../../../context/InspectionContext";

export default function GeometryComparison() {
  const { currentInspection, goldenImagePreview, pcbImagePreview } = useInspectionContext();

  const goldenImg = currentInspection?.golden_image_url || goldenImagePreview;
  const pcbImg = currentInspection?.aligned_image_url || currentInspection?.inspected_image_url || pcbImagePreview;

  return (
    <div className="comparison">
      <h2>Comparaison visuelle</h2>

      <div className="images">
        <div>
          <p>Golden Board (Référence)</p>
          {goldenImg ? (
            <img
              src={goldenImg}
              alt="Golden Board"
              style={{ width: "100%", height: "200px", objectFit: "contain", borderRadius: "12px", background: "#0F172A" }}
            />
          ) : (
            <div className="image-placeholder">Golden Board</div>
          )}
        </div>

        <div>
          <p>PCB Inspecté</p>
          {pcbImg ? (
            <img
              src={pcbImg}
              alt="PCB Inspecté"
              style={{ width: "100%", height: "200px", objectFit: "contain", borderRadius: "12px", background: "#0F172A" }}
            />
          ) : (
            <div className="image-placeholder">PCB Inspecté</div>
          )}
        </div>
      </div>
    </div>
  );
}
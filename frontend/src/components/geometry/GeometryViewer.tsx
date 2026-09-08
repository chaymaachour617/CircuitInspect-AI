import "./GeometryViewer.css";
import { useInspectionContext } from "../../context/InspectionContext";

export default function GeometryViewer() {
  const { currentInspection, goldenImagePreview, pcbImagePreview } = useInspectionContext();

  const goldenImg = currentInspection?.golden_image_url || goldenImagePreview;
  const pcbImg = currentInspection?.inspected_image_url || pcbImagePreview;
  const warpImg = currentInspection?.warp_image_url || currentInspection?.aligned_image_url || pcbImagePreview;
  const diffImg = currentInspection?.difference_image_url || null;

  return (
    <div className="viewer-grid">
      <div className="viewer-card">
        <h3>Golden Board</h3>
        {goldenImg ? (
          <img
            src={goldenImg}
            alt="Golden Board"
            style={{ width: "100%", height: "200px", objectFit: "contain", borderRadius: "10px", background: "#0F172A" }}
          />
        ) : (
          <div className="image-placeholder">Image Golden</div>
        )}
      </div>

      <div className="viewer-card">
        <h3>PCB Inspecté</h3>
        {pcbImg ? (
          <img
            src={pcbImg}
            alt="PCB Inspecté"
            style={{ width: "100%", height: "200px", objectFit: "contain", borderRadius: "10px", background: "#0F172A" }}
          />
        ) : (
          <div className="image-placeholder">Image PCB</div>
        )}
      </div>

      <div className="viewer-card">
        <h3>Warp Perspective</h3>
        {warpImg ? (
          <img
            src={warpImg}
            alt="Warp Perspective"
            style={{ width: "100%", height: "200px", objectFit: "contain", borderRadius: "10px", background: "#0F172A" }}
          />
        ) : (
          <div className="image-placeholder">Warp</div>
        )}
      </div>

      <div className="viewer-card">
        <h3>Difference Image</h3>
        {diffImg ? (
          <img
            src={diffImg}
            alt="Difference Image"
            style={{ width: "100%", height: "200px", objectFit: "contain", borderRadius: "10px", background: "#0F172A" }}
          />
        ) : (
          <div className="image-placeholder">Difference</div>
        )}
      </div>
    </div>
  );
}
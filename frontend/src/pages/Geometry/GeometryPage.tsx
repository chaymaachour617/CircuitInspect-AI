import "./GeometryPage.css";

import GeometryViewer  from "../../components/geometry/GeometryViewer";
import GeometryMetrics  from "../../components/geometry/GeometryMetrics";

export default function GeometryPage() {

    return (

        <div className="geometry-page">

            <div className="page-header">

                <span>Workspace / Geometry</span>

                <h1>Analyse Géométrique</h1>

                <p>

                    Alignement automatique des PCB et comparaison avec la Golden Board.

                </p>

            </div>

            <GeometryViewer />

            <GeometryMetrics />

        </div>

    );

}
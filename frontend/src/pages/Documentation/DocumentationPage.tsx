import "./DocumentationPage.css";

import DocumentCard from "../../components/documentation/DocumentCard";
import DocumentTable from "../../components/documentation/DocumentTable";

export default function DocumentationPage() {

    return (

        <div className="documentation-page">

            <div className="page-header">

                <span className="breadcrumb">
                    Workspace / Documentation
                </span>

                <h1>Documentation Technique</h1>

                <p>
                    Consultez les datasheets, schémas électroniques,
                    BOM et documents techniques associés aux PCB.
                </p>

            </div>

            <DocumentCard />

            <DocumentTable />

        </div>

    );

}
import "./SettingsPage.css";

import SettingsCard from "../../components/settings/SettingsCard";
import SettingsForm from "../../components/settings/SettingsForm";

export default function SettingsPage() {

    return (

        <div className="settings-page">

            <div className="page-header">

                <span className="breadcrumb">

                    Workspace / Settings

                </span>

                <h1>Paramètres</h1>

                <p>

                    Configurez CircuitInspect AI et les modèles d'inspection.

                </p>

            </div>

            <SettingsCard/>

            <SettingsForm/>

        </div>

    );

}
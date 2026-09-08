import "./SettingsCard.css";

import {

Brain,

Database,

Monitor

} from "lucide-react";

export default function SettingsCard(){

return(

<div className="settings-cards">

<div className="setting-card">

<Brain size={40}/>

<h2>Modèle IA</h2>

<p>YOLOv8 + PaddleOCR</p>

</div>

<div className="setting-card">

<Database size={40}/>

<h2>Base de données</h2>

<p>PostgreSQL</p>

</div>

<div className="setting-card">

<Monitor size={40}/>

<h2>Backend</h2>

<p>FastAPI</p>

</div>

</div>

);

}
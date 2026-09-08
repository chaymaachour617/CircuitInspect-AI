import "./ReportCard.css";

import {

Download,
FileText

} from "lucide-react";

export default function ReportCard(){

return(

<div className="report-card">

<h2>

Rapport d'inspection

</h2>

<p>

Le rapport PDF est prêt.

</p>

<div className="report-buttons">

<button>

<FileText/>

Prévisualiser

</button>

<button>

<Download/>

Télécharger PDF

</button>

</div>

</div>

)

}
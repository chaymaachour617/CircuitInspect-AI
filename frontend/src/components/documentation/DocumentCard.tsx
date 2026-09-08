import "./DocumentCard.css";

import {

FileText,
BookOpen,
FolderOpen

} from "lucide-react";

export default function DocumentCard(){

return(

<div className="document-cards">

<div className="doc-card">

<FileText size={42}/>

<h2>Datasheets</h2>

<p>124 documents</p>

</div>

<div className="doc-card">

<BookOpen size={42}/>

<h2>Manuels</h2>

<p>32 documents</p>

</div>

<div className="doc-card">

<FolderOpen size={42}/>

<h2>BOM & Schémas</h2>

<p>78 documents</p>

</div>

</div>

);

}
import {

ClipboardList,
CheckCircle2,
TriangleAlert,
Activity

} from "lucide-react";

import KPICard from "./KPICard";

import "./KPI.css";

export default function KPISection(){

return(

<div className="kpi-grid">

<KPICard
icon={<ClipboardList size={24}/>}
value="148"
title="Inspections aujourd'hui"
change="+12,4 %"
color="#E8F0FF"
/>

<KPICard
icon={<CheckCircle2 size={24}/>}
value="132"
title="PCB conformes"
change="+8,6 %"
color="#EAFBF0"
/>

<KPICard
icon={<TriangleAlert size={24}/>}
value="16"
title="PCB non conformes"
change="-3,2 %"
color="#FFF2F2"
/>

<KPICard
icon={<Activity size={24}/>}
value="89,2 %"
title="Taux de conformité"
change="+2,1 %"
color="#EAF9FF"
/>

</div>

)

}
import {
    AreaChart,
    Area,
    ResponsiveContainer,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip
} from "recharts";

import "./Chart.css";

const data = [

{day:"Lun",value:105},
{day:"Mar",value:122},
{day:"Mer",value:118},
{day:"Jeu",value:143},
{day:"Ven",value:134},
{day:"Sam",value:149},
{day:"Dim",value:138}

];

export default function InspectionChart(){

return(

<div className="chart-card">

<div className="chart-header">

<div>

<h3>Volume d'inspections</h3>

<p>Nombre d'inspections réalisées · 7 derniers jours</p>

</div>

<select>

<option>Cette semaine</option>

<option>30 jours</option>

</select>

</div>

<div className="chart">

<ResponsiveContainer>

<AreaChart data={data}>

<CartesianGrid strokeDasharray="4"/>

<XAxis dataKey="day"/>

<YAxis/>

<Tooltip/>

<Area

type="monotone"

dataKey="value"

stroke="#246BFD"

fill="#DCE9FF"

strokeWidth={3}

/>

</AreaChart>

</ResponsiveContainer>

</div>

</div>

)

}
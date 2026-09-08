import "./Stepper.css";

export default function Stepper(){

const steps=[

"Identification",

"Import",

"Alignement",

"Inspection IA",

"Validation",

"Rapport"

];

return(

<div className="stepper">

{

steps.map((step,index)=>(

<div className="step">

<div className={`circle ${index===0?"active":""}`}>

{index+1}

</div>

<span>{step}</span>

</div>

))

}

</div>

);

}
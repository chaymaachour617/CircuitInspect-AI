import "./KPI.css";

interface Props{

    icon: React.ReactNode;

    value:string;

    title:string;

    change:string;

    color:string;

}

export default function KPICard({

    icon,
    value,
    title,
    change,
    color

}:Props){

    return(

        <div className="kpi-card">

            <div className="kpi-top">

                <div
                    className="kpi-icon"
                    style={{background:color}}
                >

                    {icon}

                </div>

                <span className="kpi-badge">

                    {change}

                </span>

            </div>

            <h2>{value}</h2>

            <p>{title}</p>

            <small>

                vs. période précédente

            </small>

        </div>

    )

}
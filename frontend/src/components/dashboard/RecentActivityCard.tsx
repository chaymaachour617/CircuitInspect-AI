import "./RecentActivityCard.css";
import { ArrowRight, MoreHorizontal } from "lucide-react";

const inspections = [
  {
    id: "INS-240618-084",
    pcb: "PCB-CTRL-042",
    model: "CTRL-X4 Rev B",
    date: "Aujourd'hui, 10:42",
    defects: 0,
    confidence: "98,7 %",
    status: "Conforme",
  },
  {
    id: "INS-240618-083",
    pcb: "PCB-PWR-018",
    model: "Power Module 2.1",
    date: "Aujourd'hui, 10:18",
    defects: 3,
    confidence: "94,2 %",
    status: "Non conforme",
  },
  {
    id: "INS-240618-082",
    pcb: "PCB-IO-107",
    model: "IO Board Rev A",
    date: "Aujourd'hui, 09:56",
    defects: 1,
    confidence: "96,1 %",
    status: "À vérifier",
  },
  {
    id: "INS-240618-081",
    pcb: "PCB-CTRL-042",
    model: "CTRL-X4 Rev B",
    date: "Aujourd'hui, 09:24",
    defects: 0,
    confidence: "99,1 %",
    status: "Conforme",
  },
];

export default function RecentActivityCard() {
  return (
    <div className="recent-card">

      <div className="recent-header">

        <div>
          <h3>Activité récente</h3>
          <p>Dernières inspections enregistrées</p>
        </div>

        <button className="view-all">
          Voir tout
          <ArrowRight size={18}/>
        </button>

      </div>

      <table>

        <thead>

          <tr>

            <th>ID</th>

            <th>PCB</th>

            <th>Date</th>

            <th>Défauts</th>

            <th>Confiance</th>

            <th>Statut</th>

            <th></th>

          </tr>

        </thead>

        <tbody>

          {inspections.map((item)=>(

            <tr key={item.id}>

              <td className="blue">{item.id}</td>

              <td>

                <strong>{item.pcb}</strong>

                <span>{item.model}</span>

              </td>

              <td>{item.date}</td>

              <td>{item.defects}</td>

              <td>{item.confidence}</td>

              <td>

                <span
                  className={`status ${item.status}`}
                >
                  {item.status}
                </span>

              </td>

              <td>

                <MoreHorizontal size={20}/>

              </td>

            </tr>

          ))}

        </tbody>

      </table>

    </div>
  );
}
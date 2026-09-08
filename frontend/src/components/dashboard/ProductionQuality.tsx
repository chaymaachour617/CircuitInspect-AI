import {
    PieChart,
    Pie,
    Cell,
    ResponsiveContainer
} from "recharts";

import "./ProductionQuality.css";

const data = [

    {
        name: "Conformes",
        value: 132,
        color: "#16A34A",
    },

    {
        name: "Non conformes",
        value: 16,
        color: "#DC2626",
    },

];

export default function ProductionQuality() {

    return (

        <div className="quality-card">

            <div className="quality-header">

                <div>

                    <h3>Qualité de production</h3>

                    <p>Répartition des résultats</p>

                </div>

            </div>

            <div className="quality-chart">

                <ResponsiveContainer
                    width={280}
                    height={280}
                >

                    <PieChart>

                        <Pie

                            data={data}

                            innerRadius={75}

                            outerRadius={105}

                            dataKey="value"

                            stroke="none"

                        >

                            {

                                data.map((entry, index) => (

                                    <Cell

                                        key={index}

                                        fill={entry.color}

                                    />

                                ))

                            }

                        </Pie>

                    </PieChart>

                </ResponsiveContainer>

                <div className="quality-center">

                    <h2>89,2%</h2>

                    <span>conforme</span>

                </div>

            </div>

            <div className="quality-footer">

                <div>

                    <span className="green-dot"></span>

                    Conformes

                    <strong>132</strong>

                </div>

                <div>

                    <span className="red-dot"></span>

                    Non conformes

                    <strong>16</strong>

                </div>

            </div>

        </div>

    );

}
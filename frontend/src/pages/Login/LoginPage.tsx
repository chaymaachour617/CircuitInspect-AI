import "./LoginPage.css";

import LoginForm from "../../components/auth/LoginForm";

import {

    Cpu,

    ScanSearch,

    ShieldCheck

} from "lucide-react";

export default function LoginPage() {

    return (

        <div className="login-page">

            <div className="login-left">

                <div className="logo">

                    <Cpu color="#56DFFF" size={34}/>

                    <h2>

                        CircuitInspect <span>AI</span>

                    </h2>

                </div>

                <div className="hero">

                    <p className="subtitle">

                        INTELLIGENCE • PRÉCISION • TRAÇABILITÉ

                    </p>

                    <h1>

                        L'inspection PCB,

                        <br/>

                        <span>

                            augmentée par l'IA.

                        </span>

                    </h1>

                    <p className="description">

                        Une plateforme AOI conçue pour rendre chaque décision qualité

                        plus rapide, plus fiable et parfaitement traçable.

                    </p>

                    <div className="features">

                        <div className="feature">

                            <ScanSearch size={24}/>

                            <div>

                                <h3>Inspection automatique</h3>

                                <p>Analyse complète en quelques secondes</p>

                            </div>

                        </div>

                        <div className="feature">

                            <Cpu size={24}/>

                            <div>

                                <h3>Détection IA</h3>

                                <p>YOLO, OCR et diagnostic intelligent</p>

                            </div>

                        </div>

                        <div className="feature">

                            <ShieldCheck size={24}/>

                            <div>

                                <h3>Traçabilité industrielle</h3>

                                <p>Chaque carte, chaque décision enregistrée</p>

                            </div>

                        </div>

                    </div>

                </div>

                <div className="footer-left">

                    © 2026 CircuitInspect AI

                    <span>

                        v1.0.0

                    </span>

                </div>

            </div>

            <div className="login-right">

                <LoginForm/>

            </div>

        </div>

    );

}
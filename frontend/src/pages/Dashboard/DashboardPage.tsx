import Hero from "../../components/dashboard/Hero";
import KPISection from "../../components/dashboard/KPISection";
import InspectionChart from "../../components/dashboard/InspectionChart";
import ProductionQuality from "../../components/dashboard/ProductionQuality";
import TopDefectsCard from "../../components/dashboard/TopDefectsCard";
import RecentActivityCard from "../../components/dashboard/RecentActivityCard";
import AlertCards from "../../components/dashboard/AlertCards";

export default function DashboardPage() {
  return (
    <>
      <Hero />
      <KPISection />

      {/* Ligne 1 */}
      <div className="dashboard-row">
        <InspectionChart />
        <ProductionQuality />
      </div>

      {/* Ligne 2 */}
      <div className="dashboard-row">
        <TopDefectsCard />
        <AlertCards />
      </div>

      {/* Ligne 3 */}
      <RecentActivityCard />
    </>
  );
}

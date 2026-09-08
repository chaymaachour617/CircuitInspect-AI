import "./HistoryPage.css";
import HistoryToolbar from "../../components/history/HistoryToolbar";
import HistoryTable from "../../components/history/HistoryTable";
import { useHistory } from "../../hooks/useHistory";

export default function HistoryPage() {
  const {
    history,
    totalCount,
    loading,
    searchTerm,
    setSearchTerm,
    statusFilter,
    setStatusFilter,
    currentPage,
    setCurrentPage,
    totalPages,
    exportCSV,
  } = useHistory();

  return (
    <div className="history-page">
      <div className="page-header">
        <div>
          <span className="breadcrumb">Workspace / Historique</span>
          <h1>Historique des inspections ({totalCount})</h1>
          <p>Consultez toutes les inspections réalisées sur la plateforme.</p>
        </div>
      </div>

      <HistoryToolbar
        searchTerm={searchTerm}
        onSearchChange={setSearchTerm}
        statusFilter={statusFilter}
        onFilterChange={setStatusFilter}
        onExport={exportCSV}
      />

      <HistoryTable
        inspections={history}
        loading={loading}
        currentPage={currentPage}
        totalPages={totalPages}
        onPageChange={setCurrentPage}
      />
    </div>
  );
}
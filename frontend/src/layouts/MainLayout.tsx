import { Outlet } from "react-router-dom";

function MainLayout() {
  return (
    <div className="flex h-screen bg-slate-100">
      <aside className="w-72 bg-slate-900">
        Sidebar
      </aside>

      <div className="flex flex-col flex-1">

        <header className="h-20 bg-white border-b">
          Header
        </header>

        <main className="flex-1 p-8 overflow-auto">

          <Outlet />

        </main>

      </div>

    </div>
  );
}

export default MainLayout;
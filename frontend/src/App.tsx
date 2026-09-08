import AppRouter from "./routes/AppRouter";
import { InspectionProvider } from "./context/InspectionContext";

function App() {
  return (
    <InspectionProvider>
      <AppRouter />
    </InspectionProvider>
  );
}

export default App;
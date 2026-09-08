import { createContext, useContext, useState, ReactNode } from "react";
import type { InspectionResponsePayload } from "../types";

interface InspectionContextType {
  currentInspection: InspectionResponsePayload | null;
  setCurrentInspection: (data: InspectionResponsePayload | null) => void;
  goldenImageFile: File | null;
  setGoldenImageFile: (file: File | null) => void;
  pcbImageFile: File | null;
  setPcbImageFile: (file: File | null) => void;
  goldenImagePreview: string | null;
  setGoldenImagePreview: (url: string | null) => void;
  pcbImagePreview: string | null;
  setPcbImagePreview: (url: string | null) => void;
}

const InspectionContext = createContext<InspectionContextType | undefined>(undefined);

export function InspectionProvider({ children }: { children: ReactNode }) {
  const [currentInspection, setCurrentInspection] = useState<InspectionResponsePayload | null>(null);
  const [goldenImageFile, setGoldenImageFile] = useState<File | null>(null);
  const [pcbImageFile, setPcbImageFile] = useState<File | null>(null);
  const [goldenImagePreview, setGoldenImagePreview] = useState<string | null>(null);
  const [pcbImagePreview, setPcbImagePreview] = useState<string | null>(null);

  return (
    <InspectionContext.Provider
      value={{
        currentInspection,
        setCurrentInspection,
        goldenImageFile,
        setGoldenImageFile,
        pcbImageFile,
        setPcbImageFile,
        goldenImagePreview,
        setGoldenImagePreview,
        pcbImagePreview,
        setPcbImagePreview,
      }}
    >
      {children}
    </InspectionContext.Provider>
  );
}

export function useInspectionContext() {
  const context = useContext(InspectionContext);
  if (!context) {
    throw new Error("useInspectionContext must be used within an InspectionProvider");
  }
  return context;
}

/**
 * CircuitInspect AI - Unified TypeScript Definitions
 */

export interface PCB {
  id: number;
  pcb_code: string;
  model: string;
  version: string;
  manufacturer: string;
  description?: string;
  status: "ACTIVE" | "INACTIVE";
  created_at?: string;
}

export interface PCBInput {
  pcb_code: string;
  model: string;
  version: string;
  manufacturer: string;
  description?: string;
  status: "ACTIVE" | "INACTIVE";
}

export interface Defect {
  id?: number | string;
  defect_type?: string;
  name: string;
  severity: "CRITICAL" | "HIGH" | "MEDIUM" | "LOW" | string;
  confidence: number;
  bbox?: number[];
  description?: string;
}

export interface OCRItem {
  text: string;
  confidence: number;
  bbox?: number[];
}

export interface BarcodeItem {
  data: string;
  type: string;
  bbox?: number[];
}

export interface GeometryResult {
  success: boolean;
  processing_time: number;
  image_width: number;
  image_height: number;
  keypoints_reference: number;
  keypoints_target: number;
  matches: number;
  good_matches: number;
  alignment_score: number;
  rotation_angle: number;
  translation_x: number;
  translation_y: number;
  scale: number;
  homography_matrix: number[][] | null;
}

export interface InspectionResponsePayload {
  pcb_id: string;
  image_name: string;
  status: "PASSED" | "FAILED" | "WARNING" | string;
  processing_time: number;
  geometry_result: GeometryResult;
  defects: Defect[];
  ocr_result?: { texts?: OCRItem[]; items?: OCRItem[] } | OCRItem[];
  barcode_result?: { barcodes?: BarcodeItem[]; items?: BarcodeItem[] } | BarcodeItem[];
  detection_result?: { detections?: Defect[]; count?: number };
  warnings: string[];
  errors: string[];
  golden_image_url?: string;
  inspected_image_url?: string;
  aligned_image_url?: string;
  difference_image_url?: string;
  warp_image_url?: string;
}

export interface InspectionHistoryRecord {
  id: number | string;
  pcb: string;
  date: string;
  defect: string;
  confidence: string;
  status: "PASSED" | "FAILED";
  processing_time?: number;
}

export interface ReportRecord {
  id: string;
  pcb: string;
  date: string;
  status: string;
  title?: string;
  summary?: string;
}

export interface SystemSettings {
  backendUrl: string;
  yoloModel: string;
  ocrEngine: string;
  language: string;
}

import { apiUrl } from "../api/client";

export interface UploadZipResponsePayload {
  status: string;
  client_id: number;
  customer_id: number;
  project_id: number;
  ingestion_job_id: number;
  filename: string;
  size_bytes: number;
}

export interface IngestionJobStatusPayload {
  id: number;
  project_id: number;
  status: string;
  source_uri: string | null;
}

interface ApiErrorPayload {
  detail?: string;
}

export async function uploadZip(formData: FormData): Promise<UploadZipResponsePayload> {
  const response = await fetch(apiUrl("/upload_zip"), {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    let detail = `Upload failed with status ${response.status}`;
    try {
      const errorBody = (await response.json()) as ApiErrorPayload;
      if (typeof errorBody.detail === "string" && errorBody.detail.trim()) {
        detail = errorBody.detail;
      }
    } catch {
      // ignore non-JSON error bodies
    }
    throw new Error(detail);
  }

  const body: unknown = await response.json();
  const data = body as Partial<UploadZipResponsePayload>;
  return {
    status: typeof data.status === "string" ? data.status : "",
    client_id: Number(data.client_id),
    customer_id: Number(data.customer_id),
    project_id: Number(data.project_id),
    ingestion_job_id: Number(data.ingestion_job_id) || 0,
    filename: typeof data.filename === "string" ? data.filename : "",
    size_bytes: Number(data.size_bytes) || 0,
  };
}

export async function getIngestionJobStatus(ingestionJobId: number): Promise<IngestionJobStatusPayload> {
  const response = await fetch(apiUrl(`/ingestion_jobs/${ingestionJobId}`), {
    method: "GET",
  });

  if (!response.ok) {
    let detail = `Status request failed with status ${response.status}`;
    try {
      const errorBody = (await response.json()) as ApiErrorPayload;
      if (typeof errorBody.detail === "string" && errorBody.detail.trim()) {
        detail = errorBody.detail;
      }
    } catch {
      // ignore non-JSON error bodies
    }
    throw new Error(detail);
  }

  const body: unknown = await response.json();
  const data = body as Partial<IngestionJobStatusPayload>;
  return {
    id: Number(data.id) || 0,
    project_id: Number(data.project_id) || 0,
    status: typeof data.status === "string" ? data.status : "",
    source_uri: typeof data.source_uri === "string" ? data.source_uri : null,
  };
}

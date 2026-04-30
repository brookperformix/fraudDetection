import { FormEvent, useId, useState } from "react";
import { getIngestionJobStatus, uploadZip } from "../services/uploadZipService";
import "./ZipUpload.css";

function parsePositiveInt(raw: string, label: string): number {
  const trimmed = raw.trim();
  if (!trimmed) {
    throw new Error(`${label} is required.`);
  }
  const n = Number.parseInt(trimmed, 10);
  if (!Number.isFinite(n) || n <= 0) {
    throw new Error(`${label} must be a positive whole number.`);
  }
  return n;
}

export default function ZipUpload() {
  const formId = useId();
  const [clientId, setClientId] = useState("");
  const [customerId, setCustomerId] = useState("");
  const [projectId, setProjectId] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isPolling, setIsPolling] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [resultSummary, setResultSummary] = useState<string | null>(null);
  const [jobStatus, setJobStatus] = useState<string | null>(null);

  async function pollIngestionJob(ingestionJobId: number): Promise<void> {
    setIsPolling(true);
    try {
      for (let attempt = 0; attempt < 20; attempt += 1) {
        const statusPayload = await getIngestionJobStatus(ingestionJobId);
        const nextStatus = statusPayload.status || "unknown";
        setJobStatus(nextStatus);

        if (nextStatus === "succeeded" || nextStatus === "failed") {
          return;
        }
        await new Promise((resolve) => {
          window.setTimeout(resolve, 1500);
        });
      }
    } finally {
      setIsPolling(false);
    }
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    setError(null);
    setResultSummary(null);
    setJobStatus(null);

    if (!file) {
      setError("Please choose a .zip file.");
      return;
    }
    if (!file.name.toLowerCase().endsWith(".zip")) {
      setError("The selected file must use a .zip extension.");
      return;
    }

    let client: number;
    let customer: number;
    let project: number;
    try {
      client = parsePositiveInt(clientId, "Client ID");
      customer = parsePositiveInt(customerId, "Customer ID");
      project = parsePositiveInt(projectId, "Project ID");
    } catch (validationError) {
      setError(validationError instanceof Error ? validationError.message : "Invalid IDs.");
      return;
    }

    const formData = new FormData();
    formData.append("client_id", String(client));
    formData.append("customer_id", String(customer));
    formData.append("project_id", String(project));
    formData.append("file", file);

    setIsSubmitting(true);
    try {
      const res = await uploadZip(formData);
      setResultSummary(
        `Status: ${res.status}\nFile: ${res.filename} (${res.size_bytes} bytes)\n` +
          `Client: ${res.client_id}, Customer: ${res.customer_id}, Project: ${res.project_id}\n` +
          `Ingestion Job ID: ${res.ingestion_job_id}`,
      );
      if (res.ingestion_job_id > 0) {
        await pollIngestionJob(res.ingestion_job_id);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : "Upload failed.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="zip-upload" aria-labelledby={`${formId}-legend`}>
      <form className="zip-upload__form" onSubmit={handleSubmit}>
        <fieldset className="zip-upload__fieldset">
          <legend id={`${formId}-legend`} className="zip-upload__legend">
            Upload ZIP archive
          </legend>

          <div className="zip-upload__field">
            <label className="zip-upload__label" htmlFor={`${formId}-client`}>
              Client ID
            </label>
            <input
              id={`${formId}-client`}
              className="zip-upload__input"
              type="text"
              inputMode="numeric"
              autoComplete="off"
              value={clientId}
              onChange={(e) => setClientId(e.target.value)}
              disabled={isSubmitting}
            />
          </div>

          <div className="zip-upload__field">
            <label className="zip-upload__label" htmlFor={`${formId}-customer`}>
              Customer ID
            </label>
            <input
              id={`${formId}-customer`}
              className="zip-upload__input"
              type="text"
              inputMode="numeric"
              autoComplete="off"
              value={customerId}
              onChange={(e) => setCustomerId(e.target.value)}
              disabled={isSubmitting}
            />
          </div>

          <div className="zip-upload__field">
            <label className="zip-upload__label" htmlFor={`${formId}-project`}>
              Project ID
            </label>
            <input
              id={`${formId}-project`}
              className="zip-upload__input"
              type="text"
              inputMode="numeric"
              autoComplete="off"
              value={projectId}
              onChange={(e) => setProjectId(e.target.value)}
              disabled={isSubmitting}
            />
          </div>

          <div className="zip-upload__field zip-upload__field--file">
            <label className="zip-upload__label" htmlFor={`${formId}-file`}>
              ZIP file
            </label>
            <input
              id={`${formId}-file`}
              className="zip-upload__file"
              type="file"
              accept=".zip,application/zip"
              disabled={isSubmitting}
              onChange={(e) => setFile(e.target.files?.[0] ?? null)}
            />
          </div>
        </fieldset>

        <div className="zip-upload__actions">
          <button type="submit" className="btn-primary" disabled={isSubmitting || isPolling}>
            {isSubmitting ? "Uploading…" : "Upload"}
          </button>
          <p className="zip-upload__hint muted">Server accepts a single .zip up to 100&nbsp;MiB.</p>
        </div>
      </form>

      {error ? (
        <p className="zip-upload__error" role="alert">
          {error}
        </p>
      ) : null}
      {jobStatus ? (
        <p className="zip-upload__job-status">
          Ingestion job status: <strong>{jobStatus}</strong>
          {isPolling ? " (polling…)" : ""}
        </p>
      ) : null}
      {resultSummary ? <pre className="zip-upload__result">{resultSummary}</pre> : null}
    </section>
  );
}

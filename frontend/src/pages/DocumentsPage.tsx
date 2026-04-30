import { Link } from "react-router-dom";
import { OneColumnPageLayout } from "../components/OneColumnPageLayout";
import ZipUpload from "../components/ZipUpload";
import "./DocumentsPage.css";

export default function DocumentsPage() {
  return (
    <OneColumnPageLayout
      header={<span>Documents</span>}
      footer={<span>City Engineering Assistant</span>}
      main={
        <>
          <h1 className="documents-page__title">Documents</h1>
          <p className="muted">Upload and manage project documents.</p>
          <ZipUpload />
          <p className="muted">
            <Link to="/dashboard">Back to dashboard</Link>
          </p>
        </>
      }
    />
  );
}

import type { ReactNode } from "react";
import "./OneColumnPageLayout.css";

export interface OneColumnPageLayoutProps {
  /** Content below the “Header” region label. */
  header?: ReactNode;
  /** Content below the “Main content” region label (single center column). */
  main: ReactNode;
  /** Content below the “Footer” region label. */
  footer?: ReactNode;
}

/**
 * App shell: full-width header and footer with a single full-width main column.
 */
export function OneColumnPageLayout({ header, main, footer }: OneColumnPageLayoutProps) {
  return (
    <div className="one-column-layout">
      <header className="one-column-layout__header">
        <div className="one-column-layout__region-label">Header</div>
        {header}
      </header>

      <div className="one-column-layout__middle">
        <main className="one-column-layout__main_content">
          <div className="one-column-layout__region-label">Main content</div>
          {main}
        </main>
      </div>

      <footer className="one-column-layout__footer">
        <div className="one-column-layout__region-label">Footer</div>
        {footer}
      </footer>
    </div>
  );
}

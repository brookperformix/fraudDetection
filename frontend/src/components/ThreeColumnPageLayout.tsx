import type { ReactNode } from "react";
import type { MainMenuItem } from "../types/mainMenu";
import { MainMenu } from "./MainMenu";
import "./ThreeColumnPageLayout.css";

export interface ThreeColumnPageLayoutProps {
  /** Content below the “Header” region label. */
  header?: ReactNode;
  /**
   * Optional structured navigation; when non-empty, rendered in the menu column
   * instead of `menu`.
   */
  mainMenuItems?: readonly MainMenuItem[];
  /** Fallback menu body when `mainMenuItems` is absent or empty. */
  menu?: ReactNode;
  /** Content below the “Main content” region label (primary column). */
  main: ReactNode;
  /** Content below the “Status” region label. */
  status?: ReactNode;
  /** Content below the “Footer” region label. */
  footer?: ReactNode;
}

/**
 * App shell: full-width header and footer with a middle row of three columns (1/6 · 2/3 · 1/6).
 */
export function ThreeColumnPageLayout({
  header,
  mainMenuItems,
  menu,
  main,
  status,
  footer,
}: ThreeColumnPageLayoutProps) {
  const menuBody =
    mainMenuItems && mainMenuItems.length > 0 ? <MainMenu items={mainMenuItems} /> : menu;

  return (
    <div className="three-column-layout">
      <header className="three-column-layout__header">
        <div className="three-column-layout__region-label">Header</div>
        {header}
      </header>

      <div className="three-column-layout__middle">
        <aside className="three-column-layout__menu" aria-label="Menu">
          <div className="three-column-layout__region-label">Menu</div>
          {menuBody}
        </aside>

        <main className="three-column-layout__main">
          <div className="three-column-layout__region-label">Main content</div>
          {main}
        </main>

        <aside className="three-column-layout__status" aria-label="Status">
          <div className="three-column-layout__region-label">Status</div>
          {status}
        </aside>
      </div>

      <footer className="three-column-layout__footer">
        <div className="three-column-layout__region-label">Footer</div>
        {footer}
      </footer>
    </div>
  );
}

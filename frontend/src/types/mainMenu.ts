/**
 * Two-level main navigation: branches expand in place; leaves navigate via `path`.
 */
export interface MainMenuItem {
  readonly id: string;
  readonly label: string;
  /** Set on leaves; when `children` is non-empty, `path` is ignored for navigation. */
  readonly path?: string;
  readonly children?: readonly MainMenuItem[];
}

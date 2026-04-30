import type { MainMenuItem } from "../types/mainMenu";

/**
 * Menu definition for the dashboard shell. Other pages can import a different
 * constant from this file (or another module) and pass it as `mainMenuItems`.
 */
export const dashboardMainMenuItems: readonly MainMenuItem[] = [
  { id: "dashboard", label: "Dashboard", path: "/dashboard" },
  {
    id: "library",
    label: "Library",
    children: [
      { id: "library-documents", label: "Documents", path: "/documents" },
      { id: "library-reports", label: "Reports", path: "/reports" },
    ],
  },
  { id: "login", label: "Login page", path: "/login" },
];

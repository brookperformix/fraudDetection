import ChatFullView from "../components/ChatFullView";
import { ThreeColumnPageLayout } from "../components/ThreeColumnPageLayout";
import { dashboardMainMenuItems } from "../data/mainMenuItems";

export default function DashboardPage() {
  return (
    <ThreeColumnPageLayout
      header="header"
      mainMenuItems={dashboardMainMenuItems}
      status="status"
      footer="footer"
      main={<ChatFullView />}
    />
  );
}

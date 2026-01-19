import { Helmet } from "react-helmet-async";
import { DashboardView } from "../sections/dashboard/DashboardView";

export default function DashboardPage() {
  return (
    <>
      <Helmet>
        <title> Dashboard | FLAI </title>
      </Helmet>
      <DashboardView />
    </>
  );
}

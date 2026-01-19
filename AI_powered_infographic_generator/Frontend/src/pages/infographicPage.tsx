import { Helmet } from "react-helmet-async";
import { InfographicView } from "../sections/infographic/InfographicView";

export default function InfographicPage() {
  return (
    <>
      <Helmet>
        <title> Infographic | FLAI </title>
      </Helmet>
      <InfographicView />
    </>
  );
}

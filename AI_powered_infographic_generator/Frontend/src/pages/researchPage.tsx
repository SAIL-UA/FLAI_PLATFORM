import { Helmet } from "react-helmet-async";
import { ResearchView } from "../sections/research/ResearchView";
export default function ResearchPage() {
  return (
    <>
      <Helmet>
        <title> Research | FLAI </title>
      </Helmet>
      <ResearchView />
    </>
  );
}

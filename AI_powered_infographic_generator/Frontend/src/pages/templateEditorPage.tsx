import { Helmet } from "react-helmet-async";
import { TemplateEditorView } from "../sections/templateEditor/TemplateEditorView";

export default function TemplateEditorPage() {
  return (
    <>
      <Helmet>
        <title>Template Editor | FLAI</title>
      </Helmet>
      <TemplateEditorView />
    </>
  );
}

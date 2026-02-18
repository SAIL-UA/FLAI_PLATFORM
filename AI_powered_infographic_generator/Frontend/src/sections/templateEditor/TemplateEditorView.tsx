import { useState, useRef, useCallback, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import Sidebar from "../../components/static/sidebar";
import { assetUrl } from "../../utils/assets";
import { renderInfographicToCanvas, type InfographicTestData } from "../../utils/renderInfographic";
import { CUSTOM_TEMPLATES_KEY, type TextZone, ImageZone, TemplateZones, TemplateLayout } from "../../components/InfographicLayouts/templateLayout";

const ZONE_TYPES = [
  { key: "title", label: "Title", isText: true },
  { key: "location", label: "Location", isText: true },
  { key: "date", label: "Date", isText: true },
  { key: "warming", label: "Warming", isText: true },
  { key: "callToAction", label: "Call to Action", isText: true },
  { key: "dateDuration", label: "Date/Duration", isText: true },
  { key: "overallStory", label: "Overall Story", isText: true },
  { key: "imagePath", label: "Image Path (text)", isText: true },
  { key: "source", label: "Source/Attribution", isText: true },
  { key: "emergencyContact", label: "Emergency Contact", isText: true },
  { key: "userImage", label: "User Image (photo area)", isText: false },
] as const;

type ZoneKey = (typeof ZONE_TYPES)[number]["key"];

interface ZoneItem {
  id: string;
  type: ZoneKey;
  data: TextZone | ImageZone;
}

const defaultTextZone = (): TextZone => ({
  x: 0,
  y: 0,
  width: 200,
  height: 40,
  fontSize: 50,
  fontFamily: "Arial",
  fontWeight: "normal",
  align: "left",
  verticalAlign: "top",
  color: "#000000",
});

const defaultImageZone = (): ImageZone => ({
  x: 0,
  y: 0,
  width: 400,
  height: 400,
});

const PRESET_IMAGES = [
  { label: "Original template", path: "images/infograph_templates/templates/Infographic1_Template.jpg", w: 3000, h: 2000 },
  { label: "Modern template", path: "images/infograph_templates/templates/Infographic2_Template.jpg", w: 1600, h: 900 },
  { label: "Infographic3 template", path: "images/infograph_templates/templates/Infographic3_Template.jpg", w: 1600, h: 1050 },
];

const SAMPLE_TEST_DATA: InfographicTestData = {
  title: "Flood preparation",
  location: "Houston, Texas",
  warming: "Houston is prone to severe flooding due to its flat terrain, high rainfall, and numerous bayous.",
  callToAction: "Stay informed, prepare an emergency kit, and know your evacuation routes.",
  dateDuration: "Expected flood period: June 10–15, 2025",
  overallStory: "Residents of Houston, Texas need to be vigilant about the risk of severe flooding, particularly during hurricane season. Stay informed, prepare adequately, and take preventive measures to protect lives and property.",
  imagePath: "Sample_Flood_Image_2025",
  source: "Source: NOAA, National Weather Service",
  emergencyContact: "Emergency: 911 | FEMA: 1-800-621-3362",
};

export function TemplateEditorView() {
  const [isOpen, setIsOpen] = useState(() => localStorage.getItem("sidebarOpen") === "true");
  const navigate = useNavigate();
  const containerRef = useRef<HTMLDivElement>(null);
  const [templateName, setTemplateName] = useState("MyTemplate");
  const [backgroundUrl, setBackgroundUrl] = useState(PRESET_IMAGES[0].path);
  const [baseWidth, setBaseWidth] = useState(3000);
  const [baseHeight, setBaseHeight] = useState(2000);
  const [zones, setZones] = useState<ZoneItem[]>([]);
  const [selectedZoneId, setSelectedZoneId] = useState<string | null>(null);
  const [zoneTypeToAdd, setZoneTypeToAdd] = useState<ZoneKey>("title");
  const [isDrawing, setIsDrawing] = useState(false);
  const [drawRect, setDrawRect] = useState<{ x: number; y: number; w: number; h: number } | null>(null);
  const [showTestModal, setShowTestModal] = useState(false);
  const [testRendering, setTestRendering] = useState(false);
  const testCanvasRef = useRef<HTMLCanvasElement>(null);

  type ResizeHandle = "n" | "s" | "e" | "w" | "ne" | "nw" | "se" | "sw";
  const [dragState, setDragState] = useState<{
    zoneId: string;
    startMouseX: number;
    startMouseY: number;
    startX: number;
    startY: number;
    hasMoved: boolean;
  } | null>(null);
  const [resizeState, setResizeState] = useState<{
    zoneId: string;
    handle: ResizeHandle;
    startMouseX: number;
    startMouseY: number;
    startX: number;
    startY: number;
    startWidth: number;
    startHeight: number;
  } | null>(null);

  useEffect(() => {
    if (!localStorage.getItem("token")) navigate("/login");
  }, [navigate]);

  const getContainerScale = useCallback(() => {
    if (!containerRef.current) return { scaleX: 1, scaleY: 1 };
    // Use clientWidth/clientHeight to exclude the border from scaling calculations.
    // getBoundingClientRect() includes the border, but absolute positioning and
    // image rendering happen inside the border (content area), causing offset errors.
    return {
      scaleX: baseWidth / containerRef.current.clientWidth,
      scaleY: baseHeight / containerRef.current.clientHeight,
    };
  }, [baseWidth, baseHeight]);

  useEffect(() => {
    if (!dragState && !resizeState) return;
    const handleMouseMove = (e: MouseEvent) => {
      if (!containerRef.current) return;
      const { scaleX, scaleY } = getContainerScale();
      const deltaTx = (e.clientX - (dragState ? dragState.startMouseX : resizeState!.startMouseX)) * scaleX;
      const deltaTy = (e.clientY - (dragState ? dragState.startMouseY : resizeState!.startMouseY)) * scaleY;

      if (dragState) {
        const moved = Math.abs(deltaTx) > 2 || Math.abs(deltaTy) > 2;
        if (moved) setDragState((d) => (d ? { ...d, hasMoved: true } : null));
        setZones((prev) =>
          prev.map((z) => {
            if (z.id !== dragState.zoneId) return z;
            const d = z.data;
            let nx = Math.round(dragState.startX + deltaTx);
            let ny = Math.round(dragState.startY + deltaTy);
            nx = Math.max(0, Math.min(baseWidth - d.width, nx));
            ny = Math.max(0, Math.min(baseHeight - d.height, ny));
            return { ...z, data: { ...d, x: nx, y: ny } };
          })
        );
      } else if (resizeState) {
        const r = resizeState;
        const handle = r.handle;
        let x = r.startX,
          y = r.startY,
          w = r.startWidth,
          h = r.startHeight;
        const minSize = 8;
        if (handle.includes("e")) {
          w = Math.max(minSize, r.startWidth + deltaTx);
        }
        if (handle.includes("w")) {
          const dw = -deltaTx;
          if (r.startWidth + dw >= minSize) {
            x = r.startX + deltaTx;
            w = r.startWidth + dw;
          }
        }
        if (handle.includes("s")) {
          h = Math.max(minSize, r.startHeight + deltaTy);
        }
        if (handle.includes("n")) {
          const dh = -deltaTy;
          if (r.startHeight + dh >= minSize) {
            y = r.startY + deltaTy;
            h = r.startHeight + dh;
          }
        }
        x = Math.max(0, Math.min(baseWidth - w, x));
        y = Math.max(0, Math.min(baseHeight - h, y));
        w = Math.max(minSize, Math.min(baseWidth - x, w));
        h = Math.max(minSize, Math.min(baseHeight - y, h));
        setZones((prev) =>
          prev.map((z) => (z.id !== r.zoneId ? z : { ...z, data: { ...z.data, x, y, width: w, height: h } }))
        );
      }
    };
    const handleMouseUp = () => {
      if (dragState && !dragState.hasMoved) {
        setSelectedZoneId(dragState.zoneId);
      }
      setDragState(null);
      setResizeState(null);
    };
    window.addEventListener("mousemove", handleMouseMove);
    window.addEventListener("mouseup", handleMouseUp);
    return () => {
      window.removeEventListener("mousemove", handleMouseMove);
      window.removeEventListener("mouseup", handleMouseUp);
    };
  }, [dragState, resizeState, baseWidth, baseHeight, getContainerScale]);

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  const templateToDisplay = useCallback(
    (tx: number, ty: number, tw: number, th: number) => {
      if (!containerRef.current) return { left: 0, top: 0, width: 0, height: 0 };
      // Use clientWidth/clientHeight (excludes border) for accurate zone overlay positioning
      const cw = containerRef.current.clientWidth;
      const ch = containerRef.current.clientHeight;
      const scaleX = cw / baseWidth;
      const scaleY = ch / baseHeight;
      return {
        left: tx * scaleX,
        top: ty * scaleY,
        width: tw * scaleX,
        height: th * scaleY,
      };
    },
    [baseWidth, baseHeight]
  );

  const handleMouseDown = (e: React.MouseEvent<HTMLDivElement>) => {
    if (!containerRef.current) return;
    const rect = containerRef.current.getBoundingClientRect();
    // Offset by clientLeft/clientTop to skip the border and get position relative to the content area
    const x = e.clientX - rect.left - containerRef.current.clientLeft;
    const y = e.clientY - rect.top - containerRef.current.clientTop;
    const cw = containerRef.current.clientWidth;
    const ch = containerRef.current.clientHeight;
    if (x < 0 || y < 0 || x > cw || y > ch) return;
    setIsDrawing(true);
    setDrawRect({ x, y, w: 0, h: 0 });
  };

  const handleMouseMove = (e: React.MouseEvent<HTMLDivElement>) => {
    if (!isDrawing || !drawRect || !containerRef.current) return;
    const rect = containerRef.current.getBoundingClientRect();
    // Offset by clientLeft/clientTop to skip the border
    const x = e.clientX - rect.left - containerRef.current.clientLeft;
    const y = e.clientY - rect.top - containerRef.current.clientTop;
    const minX = Math.max(0, Math.min(drawRect.x, x));
    const minY = Math.max(0, Math.min(drawRect.y, y));
    const w = Math.abs(x - drawRect.x);
    const h = Math.abs(y - drawRect.y);
    setDrawRect({ x: minX, y: minY, w, h });
  };

  const handleMouseUp = () => {
    if (!isDrawing || !drawRect || !containerRef.current) return;
    setIsDrawing(false);
    if (drawRect.w < 5 || drawRect.h < 5) {
      setDrawRect(null);
      return;
    }
    // Use clientWidth/clientHeight (excludes border) for accurate template coordinate conversion
    const scaleX = baseWidth / containerRef.current.clientWidth;
    const scaleY = baseHeight / containerRef.current.clientHeight;
    const x = Math.round(drawRect.x * scaleX);
    const y = Math.round(drawRect.y * scaleY);
    const width = Math.round(drawRect.w * scaleX);
    const height = Math.round(drawRect.h * scaleY);

    const isText = ZONE_TYPES.find((z) => z.key === zoneTypeToAdd)?.isText ?? true;
    const data: TextZone | ImageZone = isText
      ? { ...defaultTextZone(), x, y, width, height }
      : { ...defaultImageZone(), x, y, width, height };

    setZones((prev) => [
      ...prev,
      { id: `zone-${Date.now()}`, type: zoneTypeToAdd, data },
    ]);
    setDrawRect(null);
  };

  const removeZone = (id: string) => {
    setZones((prev) => prev.filter((z) => z.id !== id));
    if (selectedZoneId === id) setSelectedZoneId(null);
  };

  const selectedZone = selectedZoneId ? zones.find((z) => z.id === selectedZoneId) : null;
  const selectedIsText = selectedZone && ZONE_TYPES.find((t) => t.key === selectedZone.type)?.isText;

  const [previewTexts, setPreviewTexts] = useState<Record<string, string>>({});

  const updateSelectedZoneTextProps = (updates: Partial<Pick<TextZone, "color" | "align" | "verticalAlign" | "fontSize" | "fontWeight">>) => {
    if (!selectedZoneId || !selectedZone || !selectedIsText) return;
    setZones((prev) =>
      prev.map((z) =>
        z.id === selectedZoneId
          ? { ...z, data: { ...(z.data as TextZone), ...updates } }
          : z
      )
    );
  };

  const buildZonesExport = (): TemplateZones => {
    const result: TemplateZones = { userImage: { x: 0, y: 0, width: 100, height: 100 } };
    for (const z of zones) {
      if (z.type === "userImage") result.userImage = z.data as ImageZone;
      else (result as Record<string, TextZone>)[z.type] = z.data as TextZone;
    }
    return result;
  };

  const exportJson = () => {
    const base = (import.meta.env.BASE_URL || "/").replace(/\/$/, "") || "";
    const bg = backgroundUrl.startsWith("http") ? backgroundUrl : `${base}/${backgroundUrl.replace(/^\//, "")}`;
    const layout = {
      background: bg,
      baseWidth,
      baseHeight,
      zones: buildZonesExport(),
    };
    const str = JSON.stringify(layout, null, 2);
    const blob = new Blob([str], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `${templateName}-layout.json`;
    a.click();
    URL.revokeObjectURL(a.href);
  };

  const exportTypeScript = () => {
    const zonesObj = buildZonesExport();
    const lines: string[] = [];
    const formatZone = (z: TextZone | ImageZone) => {
      if ("fontSize" in z) {
        const t = z as TextZone;
        const color = t.color ?? "#000000";
        const align = t.align ?? "left";
        const verticalAlign = t.verticalAlign ?? "top";
        return `{ x: ${t.x}, y: ${t.y}, width: ${t.width}, height: ${t.height}, fontSize: ${t.fontSize}, fontFamily: "${t.fontFamily}", fontWeight: "${t.fontWeight}", align: "${align}", verticalAlign: "${verticalAlign}", color: "${color}" }`;
      }
      const i = z as ImageZone;
      return `{ x: ${i.x}, y: ${i.y}, width: ${i.width}, height: ${i.height} }`;
    };
    for (const [key, val] of Object.entries(zonesObj)) {
      if (!val) continue;
      lines.push(`        ${key}: ${formatZone(val)},`);
    }
    const zonesStr = lines.join("\n");
    const ts = `    ${templateName}: {
      background: \`\${base}/${backgroundUrl.replace(/^\//, "")}\`,
      baseWidth: ${baseWidth},
      baseHeight: ${baseHeight},
      zones: {
${zonesStr}
      },
    }`;
    const blob = new Blob([ts], { type: "text/plain" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `${templateName}-layout.txt`;
    a.click();
    URL.revokeObjectURL(a.href);
  };

  const loadPreset = (url: string, w: number, h: number) => {
    setBackgroundUrl(url);
    setBaseWidth(w);
    setBaseHeight(h);
  };

  const handleGenerateTest = () => {
    if (zones.length === 0) {
      alert("Add at least one zone to the template before generating a test infographic.");
      return;
    }
    setShowTestModal(true);
  };

  useEffect(() => {
    if (!showTestModal) return;
    setTestRendering(true);
    const id = requestAnimationFrame(() => {
      const canvas = testCanvasRef.current;
      if (!canvas) {
        setTestRendering(false);
        return;
      }
      const template: TemplateLayout = {
        background: backgroundUrl.startsWith("http") ? backgroundUrl : assetUrl(backgroundUrl.replace(/^\//, "")),
        baseWidth,
        baseHeight,
        zones: buildZonesExport(),
      };
      renderInfographicToCanvas(canvas, template, SAMPLE_TEST_DATA)
        .then(() => setTestRendering(false))
        .catch((err) => {
          setTestRendering(false);
          alert(err instanceof Error ? err.message : "Failed to render test infographic.");
        });
    });
    return () => cancelAnimationFrame(id);
  }, [showTestModal]);

  const downloadTestInfographic = () => {
    if (!testCanvasRef.current) return;
    const link = document.createElement("a");
    link.href = testCanvasRef.current.toDataURL("image/png");
    link.download = `${templateName}-test-infographic.png`;
    link.click();
  };

  const saveForGenerator = () => {
    if (zones.length === 0) {
      alert("Add at least one zone before saving for the generator.");
      return;
    }
    const name = templateName.trim() || "MyTemplate";
    const bg = backgroundUrl.startsWith("http") ? backgroundUrl : assetUrl(backgroundUrl.replace(/^\//, ""));
    const layout: TemplateLayout = {
      background: bg,
      baseWidth,
      baseHeight,
      zones: buildZonesExport(),
    };
    try {
      const raw = localStorage.getItem(CUSTOM_TEMPLATES_KEY);
      const stored = raw ? (JSON.parse(raw) as Record<string, TemplateLayout>) : {};
      stored[name] = layout;
      localStorage.setItem(CUSTOM_TEMPLATES_KEY, JSON.stringify(stored));
      if (name !== templateName) setTemplateName(name);
      alert(`"${name}" saved. It will appear under "Your saved templates" in the Infographic Generator.`);
    } catch (e) {
      alert("Failed to save: " + (e instanceof Error ? e.message : String(e)));
    }
  };

  return (
    <div className="flex h-screen">
      <Sidebar handleLogout={handleLogout} isOpen={isOpen} setIsOpen={setIsOpen} />
      <main
        className={`flex-1 overflow-auto transition-all duration-300 ${
          isOpen ? "md:ml-56" : "md:ml-16"
        }`}
      >
        <div className="p-4 max-w-7xl mx-auto">
          <h1 className="text-2xl font-bold text-slate-800 mb-4">Template Editor</h1>
          <p className="text-slate-600 text-sm mb-6">
            Load a background image, then add zones by selecting a type and drawing a rectangle on the image. Use <strong>Save for generator</strong> to use this template in the Infographic Generator (same browser). Or <strong>Export JSON/TypeScript</strong> to paste into <code className="bg-slate-100 px-1 rounded">templateLayout.ts</code> for dev.
          </p>

          <div className="flex flex-col lg:flex-row gap-6">
            {/* Left: controls */}
            <div className="w-full lg:w-72 shrink-0 space-y-4">
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Template name</label>
                <input
                  type="text"
                  value={templateName}
                  onChange={(e) => setTemplateName(e.target.value)}
                  className="w-full border border-slate-200 rounded-lg px-3 py-2 text-sm"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Background image</label>
                <select
                  className="w-full border border-slate-200 rounded-lg px-3 py-2 text-sm"
                  value={PRESET_IMAGES.find((p) => p.path === backgroundUrl) ? backgroundUrl : ""}
                  onChange={(e) => {
                    const preset = PRESET_IMAGES.find((p) => p.path === e.target.value);
                    if (preset) loadPreset(preset.path, preset.w, preset.h);
                  }}
                >
                  <option value="">Custom URL below</option>
                  {PRESET_IMAGES.map((p) => (
                    <option key={p.path} value={p.path}>{p.label}</option>
                  ))}
                </select>
                <input
                  type="text"
                  placeholder="Path (e.g. images/...) or full URL"
                  value={backgroundUrl}
                  onChange={(e) => setBackgroundUrl(e.target.value)}
                  className="w-full mt-1 border border-slate-200 rounded-lg px-3 py-2 text-sm"
                />
              </div>
              <div className="grid grid-cols-2 gap-2">
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-1">Width</label>
                  <input
                    type="number"
                    value={baseWidth}
                    onChange={(e) => setBaseWidth(Number(e.target.value) || 1000)}
                    className="w-full border border-slate-200 rounded-lg px-3 py-2 text-sm"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-slate-700 mb-1">Height</label>
                  <input
                    type="number"
                    value={baseHeight}
                    onChange={(e) => setBaseHeight(Number(e.target.value) || 1000)}
                    className="w-full border border-slate-200 rounded-lg px-3 py-2 text-sm"
                  />
                </div>
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-700 mb-1">Add zone type</label>
                <select
                  value={zoneTypeToAdd}
                  onChange={(e) => setZoneTypeToAdd(e.target.value as ZoneKey)}
                  className="w-full border border-slate-200 rounded-lg px-3 py-2 text-sm"
                >
                  {ZONE_TYPES.map((z) => (
                    <option key={z.key} value={z.key}>{z.label}</option>
                  ))}
                </select>
                <p className="text-xs text-slate-500 mt-1">Then draw a rectangle on the image below.</p>
              </div>
              <div>
                <p className="text-sm font-medium text-slate-700 mb-2">Zones ({zones.length})</p>
                <ul className="space-y-1 max-h-40 overflow-y-auto">
                  {zones.map((z) => (
                    <li
                      key={z.id}
                      role="button"
                      tabIndex={0}
                      onClick={() => setSelectedZoneId(z.id)}
                      onKeyDown={(e) => e.key === "Enter" && setSelectedZoneId(z.id)}
                      className={`flex items-center justify-between gap-2 py-1.5 px-2 rounded text-sm cursor-pointer ${
                        selectedZoneId === z.id ? "bg-blue-100 ring-1 ring-blue-300" : "bg-slate-50 hover:bg-slate-100"
                      }`}
                    >
                      <span className="truncate">{ZONE_TYPES.find((t) => t.key === z.type)?.label ?? z.type}</span>
                      <button
                        type="button"
                        onClick={(e) => {
                          e.stopPropagation();
                          removeZone(z.id);
                        }}
                        className="text-red-600 hover:underline text-xs"
                      >
                        Remove
                      </button>
                    </li>
                  ))}
                </ul>
              </div>
              {selectedZone && selectedIsText && (
                <div className="border border-slate-200 rounded-lg p-3 bg-slate-50 space-y-3">
                  <p className="text-sm font-medium text-slate-700">Text options (selected zone)</p>
                  <div>
                    <label className="block text-xs font-medium text-slate-600 mb-1">Font size</label>
                    <div className="flex items-center gap-2">
                      <button
                        type="button"
                        onClick={() => {
                          const cur = (selectedZone.data as TextZone).fontSize ?? 50;
                          updateSelectedZoneTextProps({ fontSize: Math.max(8, cur - 2) });
                        }}
                        className="w-8 h-8 flex items-center justify-center rounded bg-slate-200 text-slate-700 hover:bg-slate-300 text-lg font-bold"
                      >
                        −
                      </button>
                      <input
                        type="number"
                        min={8}
                        value={(selectedZone.data as TextZone).fontSize ?? 50}
                        onChange={(e) => updateSelectedZoneTextProps({ fontSize: Math.max(8, Number(e.target.value) || 8) })}
                        className="w-16 text-center border border-slate-200 rounded px-2 py-1.5 text-sm"
                      />
                      <button
                        type="button"
                        onClick={() => {
                          const cur = (selectedZone.data as TextZone).fontSize ?? 50;
                          updateSelectedZoneTextProps({ fontSize: cur + 2 });
                        }}
                        className="w-8 h-8 flex items-center justify-center rounded bg-slate-200 text-slate-700 hover:bg-slate-300 text-lg font-bold"
                      >
                        +
                      </button>
                    </div>
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-slate-600 mb-1">Bold</label>
                    <button
                      type="button"
                      onClick={() => {
                        const cur = (selectedZone.data as TextZone).fontWeight ?? "normal";
                        updateSelectedZoneTextProps({ fontWeight: cur === "bold" ? "normal" : "bold" });
                      }}
                      className={`px-4 py-1.5 rounded text-sm font-bold ${
                        (selectedZone.data as TextZone).fontWeight === "bold"
                          ? "bg-blue-600 text-white"
                          : "bg-slate-200 text-slate-700 hover:bg-slate-300"
                      }`}
                    >
                      B
                    </button>
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-slate-600 mb-1">Color</label>
                    <div className="flex items-center gap-2">
                      <input
                        type="color"
                        value={(selectedZone.data as TextZone).color ?? "#000000"}
                        onChange={(e) => updateSelectedZoneTextProps({ color: e.target.value })}
                        className="w-9 h-9 rounded border border-slate-300 cursor-pointer"
                      />
                      <input
                        type="text"
                        value={(selectedZone.data as TextZone).color ?? "#000000"}
                        onChange={(e) => {
                          const v = e.target.value;
                          if (/^#[0-9A-Fa-f]{6}$/.test(v) || v === "") updateSelectedZoneTextProps({ color: v || "#000000" });
                        }}
                        className="flex-1 min-w-0 border border-slate-200 rounded px-2 py-1.5 text-sm font-mono"
                        placeholder="#000000"
                      />
                    </div>
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-slate-600 mb-1">Alignment</label>
                    <div className="flex flex-wrap gap-1">
                      {(["left", "center", "right", "justify"] as const).map((align) => (
                        <button
                          key={align}
                          type="button"
                          onClick={() => updateSelectedZoneTextProps({ align })}
                          className={`flex-1 min-w-0 py-1.5 rounded text-sm font-medium capitalize ${
                            (selectedZone.data as TextZone).align === align
                              ? "bg-blue-600 text-white"
                              : "bg-slate-200 text-slate-700 hover:bg-slate-300"
                          }`}
                        >
                          {align}
                        </button>
                      ))}
                    </div>
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-slate-600 mb-1">Vertical position</label>
                    <div className="flex gap-1">
                      {(["top", "middle", "bottom"] as const).map((verticalAlign) => (
                        <button
                          key={verticalAlign}
                          type="button"
                          onClick={() => updateSelectedZoneTextProps({ verticalAlign })}
                          className={`flex-1 py-1.5 rounded text-sm font-medium capitalize ${
                            (selectedZone.data as TextZone).verticalAlign === verticalAlign
                              ? "bg-blue-600 text-white"
                              : "bg-slate-200 text-slate-700 hover:bg-slate-300"
                          }`}
                        >
                          {verticalAlign}
                        </button>
                      ))}
                    </div>
                  </div>
                  <div>
                    <label className="block text-xs font-medium text-slate-600 mb-1">Preview text</label>
                    <input
                      type="text"
                      value={previewTexts[selectedZoneId!] ?? ""}
                      onChange={(e) =>
                        setPreviewTexts((prev) => ({ ...prev, [selectedZoneId!]: e.target.value }))
                      }
                      placeholder={`Type sample text for ${ZONE_TYPES.find((t) => t.key === selectedZone.type)?.label ?? selectedZone.type}…`}
                      className="w-full border border-slate-200 rounded px-2 py-1.5 text-sm"
                    />
                  </div>
                </div>
              )}
              <div className="flex flex-wrap gap-2">
                <button
                  type="button"
                  onClick={exportJson}
                  className="px-4 py-2 rounded-lg bg-slate-800 text-white text-sm font-medium hover:bg-slate-700"
                >
                  Export JSON
                </button>
                <button
                  type="button"
                  onClick={exportTypeScript}
                  className="px-4 py-2 rounded-lg bg-blue-600 text-white text-sm font-medium hover:bg-blue-700"
                >
                  Export TypeScript
                </button>
                <button
                  type="button"
                  onClick={handleGenerateTest}
                  className="px-4 py-2 rounded-lg bg-emerald-600 text-white text-sm font-medium hover:bg-emerald-700"
                >
                  Generate test infographic
                </button>
                <button
                  type="button"
                  onClick={saveForGenerator}
                  className="px-4 py-2 rounded-lg bg-violet-600 text-white text-sm font-medium hover:bg-violet-700"
                  title="Save this template so it appears in the Infographic Generator (same browser)"
                >
                  Save for generator
                </button>
              </div>
            </div>

            {/* Right: canvas */}
            <div className="flex-1 min-w-0">
              <p className="text-sm text-slate-600 mb-1">
                Image bounds: <strong>{baseWidth} × {baseHeight}</strong> px — draw inside the orange box.
              </p>
              <div
                ref={containerRef}
                className="relative bg-slate-200 rounded-xl overflow-hidden inline-block max-w-full border-4 border-orange-500 box-border shadow-lg"
                style={{ aspectRatio: `${baseWidth} / ${baseHeight}` }}
                onMouseDown={handleMouseDown}
                onMouseMove={handleMouseMove}
                onMouseUp={handleMouseUp}
                onMouseLeave={handleMouseUp}
              >
                <img
                  src={backgroundUrl.startsWith("http") ? backgroundUrl : assetUrl(backgroundUrl.replace(/^\//, ""))}
                  alt="Template background"
                  className="block w-full h-full select-none pointer-events-none"
                  draggable={false}
                />
                {/* Zone overlays */}
                {zones.map((zone) => {
                  const d = zone.data;
                  const style = templateToDisplay(d.x, d.y, d.width, d.height);
                  const label = ZONE_TYPES.find((t) => t.key === zone.type)?.label ?? zone.type;
                  const isSelected = selectedZoneId === zone.id;
                  const isText = ZONE_TYPES.find((t) => t.key === zone.type)?.isText ?? false;
                  const textData = isText ? (d as TextZone) : null;
                  const preview = previewTexts[zone.id];
                  const displayScale = containerRef.current ? containerRef.current.clientWidth / baseWidth : 1;
                  const resizeHandles: { handle: ResizeHandle; cursor: string; style: React.CSSProperties }[] = [
                    { handle: "n", cursor: "ns-resize", style: { left: "50%", top: 0, transform: "translate(-50%, -50%)" } },
                    { handle: "s", cursor: "ns-resize", style: { left: "50%", bottom: 0, transform: "translate(-50%, 50%)" } },
                    { handle: "e", cursor: "ew-resize", style: { right: 0, top: "50%", transform: "translate(50%, -50%)" } },
                    { handle: "w", cursor: "ew-resize", style: { left: 0, top: "50%", transform: "translate(-50%, -50%)" } },
                    { handle: "ne", cursor: "nesw-resize", style: { right: 0, top: 0, transform: "translate(50%, -50%)" } },
                    { handle: "nw", cursor: "nwse-resize", style: { left: 0, top: 0, transform: "translate(-50%, -50%)" } },
                    { handle: "se", cursor: "nwse-resize", style: { right: 0, bottom: 0, transform: "translate(50%, 50%)" } },
                    { handle: "sw", cursor: "nesw-resize", style: { left: 0, bottom: 0, transform: "translate(-50%, 50%)" } },
                  ];
                  return (
                    <div
                      key={zone.id}
                      role="button"
                      tabIndex={0}
                      onMouseDown={(e) => {
                        e.stopPropagation();
                        if ((e.target as HTMLElement).closest("[data-resize-handle]")) return;
                        setDragState({
                          zoneId: zone.id,
                          startMouseX: e.clientX,
                          startMouseY: e.clientY,
                          startX: d.x,
                          startY: d.y,
                          hasMoved: false,
                        });
                      }}
                      onKeyDown={(e) => e.key === "Enter" && setSelectedZoneId(zone.id)}
                      className={`absolute border-2 flex select-none overflow-hidden ${
                        dragState?.zoneId === zone.id ? "cursor-grabbing" : "cursor-grab"
                      } ${
                        isSelected ? "border-amber-500 bg-amber-500/30 text-amber-900 ring-2 ring-amber-400" : "border-blue-500 bg-blue-500/20 text-blue-800 hover:bg-blue-500/30"
                      }`}
                      style={{
                        left: style.left,
                        top: style.top,
                        width: style.width,
                        height: style.height,
                        justifyContent: textData?.align === "center" ? "center" : textData?.align === "right" ? "flex-end" : "flex-start",
                        alignItems: textData?.verticalAlign === "middle" ? "center" : textData?.verticalAlign === "bottom" ? "flex-end" : "flex-start",
                      }}
                    >
                      {preview && textData ? (
                        <span
                          className="pointer-events-none w-full px-0.5 leading-tight"
                          style={{
                            fontSize: Math.max(8, (textData.fontSize ?? 50) * displayScale),
                            fontFamily: textData.fontFamily ?? "Arial",
                            fontWeight: textData.fontWeight ?? "normal",
                            color: textData.color ?? "#000000",
                            textAlign: (textData.align as React.CSSProperties["textAlign"]) ?? "left",
                            wordBreak: "break-word",
                          }}
                        >
                          {preview}
                        </span>
                      ) : (
                        <span className="pointer-events-none text-xs font-medium">{label}</span>
                      )}
                      {isSelected && (
                        <>
                          {resizeHandles.map(({ handle, cursor, style: handleStyle }) => (
                            <div
                              key={handle}
                              data-resize-handle
                              onMouseDown={(e) => {
                                e.stopPropagation();
                                setResizeState({
                                  zoneId: zone.id,
                                  handle,
                                  startMouseX: e.clientX,
                                  startMouseY: e.clientY,
                                  startX: d.x,
                                  startY: d.y,
                                  startWidth: d.width,
                                  startHeight: d.height,
                                });
                              }}
                              className="absolute w-3 h-3 bg-amber-600 border border-amber-800 rounded-sm z-10"
                              style={{
                                width: 12,
                                height: 12,
                                cursor,
                                ...handleStyle,
                              }}
                            />
                          ))}
                        </>
                      )}
                    </div>
                  );
                })}
                {/* Drawing preview */}
                {drawRect && (
                  <div
                    className="absolute border-2 border-dashed border-green-600 bg-green-500/20 pointer-events-none"
                    style={{
                      left: drawRect.x,
                      top: drawRect.y,
                      width: drawRect.w,
                      height: drawRect.h,
                    }}
                  />
                )}
              </div>
              <p className="text-slate-500 text-sm mt-2">
                Select a zone type above, then click and drag on the image to define the zone. Export and paste into templateLayout.ts.
              </p>
            </div>
          </div>
        </div>

        {/* Test infographic modal */}
        {showTestModal && (
          <div
            className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 p-4"
            onClick={() => setShowTestModal(false)}
          >
            <div
              className="bg-white rounded-xl shadow-xl max-w-4xl w-full max-h-[90vh] overflow-auto flex flex-col"
              onClick={(e) => e.stopPropagation()}
            >
              <div className="flex items-center justify-between p-4 border-b border-slate-200">
                <h2 className="text-lg font-semibold text-slate-800">Test infographic</h2>
                <div className="flex items-center gap-2">
                  <button
                    type="button"
                    onClick={downloadTestInfographic}
                    disabled={testRendering}
                    className="px-3 py-1.5 rounded-lg bg-slate-700 text-white text-sm font-medium hover:bg-slate-600 disabled:opacity-50"
                  >
                    Download PNG
                  </button>
                  <button
                    type="button"
                    onClick={() => setShowTestModal(false)}
                    className="px-3 py-1.5 rounded-lg bg-slate-200 text-slate-800 text-sm font-medium hover:bg-slate-300"
                  >
                    Close
                  </button>
                </div>
              </div>
              <div className="p-4 overflow-auto flex-1 flex items-center justify-center min-h-[400px] bg-slate-100 relative">
                <canvas
                  ref={testCanvasRef}
                  className="max-w-full h-auto shadow-lg"
                  style={{ maxHeight: "70vh", visibility: testRendering ? "hidden" : "visible" }}
                />
                {testRendering && (
                  <div className="absolute inset-0 flex items-center justify-center bg-slate-100/90">
                    <p className="text-slate-600">Rendering…</p>
                  </div>
                )}
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

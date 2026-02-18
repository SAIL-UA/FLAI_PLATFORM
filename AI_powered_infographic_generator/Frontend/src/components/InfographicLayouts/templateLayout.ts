export type TextZone = {
    x: number;
    y: number;
    width: number;
    height: number;
    fontSize?: number;
    fontFamily?: string;
    fontWeight?: string;
    align?: "left" | "center" | "right" | "justify";
    verticalAlign?: "top" | "middle" | "bottom";
    color?: string;
  };
  
export type ImageZone = {
    x: number;
    y: number;
    width: number;
    height: number;
  };
  
  export type TemplateZones = {
    title?: TextZone;
    location?: TextZone;
    date?: TextZone;
    warming?: TextZone;
    callToAction?: TextZone;
    dateDuration?: TextZone;
    overallStory?: TextZone;
    imagePath?: TextZone;
    source?: TextZone;
    emergencyContact?: TextZone;
    userImage: ImageZone;
  };
  
  const base = (import.meta.env.BASE_URL || "/").replace(/\/$/, "") || "";

export type TemplateLayout = {
    background: string;
    baseWidth: number;
    baseHeight: number;
    zones: TemplateZones;
  };
export const templateLayouts: Record<string, TemplateLayout>    = {
    Original: {
      background: `${base}/images/infograph_templates/templates/Infographic1_Template.jpg`,
      baseWidth: 3000,
      baseHeight: 2000,
      zones: {
        userImage: { x: 1597, y: 211.48, width: 1376, height: 1287.17 },
        title: { x: 12, y: 33, width: 1385, height: 169, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "center", verticalAlign: "middle", color: "#000000" },
        location: { x: 8, y: 227, width: 1385, height: 91, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "center", verticalAlign: "middle", color: "#000000" },
        date: { x: 1652, y: 4, width: 1334, height: 91, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "right", verticalAlign: "middle", color: "#000000" },
        warming: { x: 254, y: 367, width: 1240, height: 334, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "top", color: "#000000" },
        callToAction: { x: 257.40, y: 762.55, width: 1230.83, height: 285.45, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "top", color: "#000000" },
        dateDuration: { x: 247, y: 1109, width: 1240, height: 279, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "middle", color: "#000000" },
        overallStory: { x: 264, y: 1449, width: 1220.48, height: 350.24, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "top", color: "#000000" },
        imagePath: { x: 1597, y: 1501, width: 1372, height: 250, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "center", verticalAlign: "middle", color: "#ffffff" },
      },
    },
    Modern: {
        background: `${base}/images/infograph_templates/templates/Infographic2_Template.jpg`,
        baseWidth: 1600,
        baseHeight: 900,
        zones: {
          userImage: { x: 88.72, y: 90.20, width: 735.22, height: 721.06 },
          title: { x: 872, y: 10, width: 688.44, height: 251, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "top", color: "#000000" },
          location: { x: 941, y: 295.13, width: 312, height: 56.87, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "middle", color: "#000000" },
          date: { x: 1260, y: 294.94, width: 179, height: 55.13, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "right", verticalAlign: "middle", color: "#000000" },
          warming: { x: 965, y: 645.33, width: 598, height: 100.61, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "top", color: "#000000" },
          callToAction: { x: 965, y: 755, width: 596, height: 109, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "top", color: "#000000" },
          overallStory: { x: 872, y: 429, width: 689, height: 201.14, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "top", color: "#000000" },
          dateDuration: { x: 940, y: 355.47, width: 508, height: 55.53, fontSize: 50, fontFamily: "Arial", fontWeight: "normal", align: "center", verticalAlign: "middle", color: "#000000" },
        },
      },
    Infographic3: {
      background: `${base}/images/infograph_templates/templates/Infographic3_Template.jpg`,
      baseWidth: 1600,
      baseHeight: 1050,
      zones: {
        userImage: { x: 13, y: 659.18, width: 783.44, height: 342 },
        title: { x: 128, y: 2, width: 1467, height: 123, fontSize: 50, fontFamily: "Arial", fontWeight: "bold", align: "center", verticalAlign: "middle", color: "#ffffff" },
        location: { x: 324, y: 243, width: 355, height: 178, fontSize: 40, fontFamily: "Arial", fontWeight: "normal", align: "center", verticalAlign: "middle", color: "#000000" },
        date: { x: 12, y: 130, width: 1572, height: 62, fontSize: 38, fontFamily: "Arial", fontWeight: "bold", align: "center", verticalAlign: "middle", color: "#ffffff" },
        warming: { x: 682, y: 244, width: 722, height: 174, fontSize: 26, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "middle", color: "#000000" },
        callToAction: { x: 151.44, y: 473, width: 466.56, height: 130, fontSize: 18, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "middle", color: "#000000" },
        dateDuration: { x: 738, y: 474, width: 370, height: 133, fontSize: 34, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "middle", color: "#000000" },
        overallStory: { x: 794.72, y: 661, width: 783.28, height: 333, fontSize: 30, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "middle", color: "#000000" },
        imagePath: { x: 15.39, y: 1003, width: 778.79, height: 47, fontSize: 24, fontFamily: "Arial", fontWeight: "normal", align: "center", verticalAlign: "middle", color: "#ffffff" },
        source: { x: 802.55, y: 1004.82, width: 788.56, height: 44.54, fontSize: 24, fontFamily: "Arial", fontWeight: "normal", align: "center", verticalAlign: "middle", color: "#ffffff" },
        emergencyContact: { x: 1240, y: 474, width: 343, height: 131, fontSize: 18, fontFamily: "Arial", fontWeight: "normal", align: "left", verticalAlign: "middle", color: "#000000" },
      },
    },
  };

const CUSTOM_TEMPLATES_KEY = "flai_custom_infographic_templates";

/** Custom templates saved from the Template Editor (localStorage). */
export function getStoredCustomTemplates(): Record<string, TemplateLayout> {
  try {
    const raw = localStorage.getItem(CUSTOM_TEMPLATES_KEY);
    if (!raw) return {};
    const parsed = JSON.parse(raw) as Record<string, TemplateLayout>;
    return typeof parsed === "object" && parsed !== null ? parsed : {};
  } catch {
    return {};
  }
}

/** All templates: built-in + custom (saved from Template Editor). Use this in the generator. */
export function getTemplateLayouts(): Record<string, TemplateLayout> {
  return { ...templateLayouts, ...getStoredCustomTemplates() };
}

export { CUSTOM_TEMPLATES_KEY };

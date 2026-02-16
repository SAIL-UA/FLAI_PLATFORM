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
        title: {
          x: 100,
          y: 200,
          width: 2500,  
          height: 100,
          fontSize: 120,
          fontFamily: "Arial",
          fontWeight: "bold",
          align: "left",
        },
        location: {
          x: 100,
          y: 300,
          width: 1100,
          height: 80,
          fontSize: 100,
          fontFamily: "Arial",
          fontWeight: "normal",
          align: "left",
        },
        date: {
          x: 2600,
          y: 70,
          width: 300,
          height: 100,
          fontSize: 80,
          fontFamily: "Arial",
          fontWeight: "normal",
          align: "left",
        },
        warming: {
          x: 300,
          y: 450,
          width: 1250,
          height: 300,
          fontSize: 50,
          fontFamily: "Arial",
          fontWeight: "normal",
          align: "left",
        },
        callToAction: {
          x: 300,
          y: 840,
          width: 1250,
          height: 290,
          fontSize: 50,
          fontFamily: "Arial",
          fontWeight: "normal",
          align: "left",
        },
        dateDuration: {
          x: 300,
          y: 1250,
          width: 1250,
          height: 200,
          fontSize: 50,
          fontFamily: "Arial",
          fontWeight: "normal",
          align: "left",
        },
        overallStory: {
          x: 300,
          y: 1500,
          width: 1250,
          height: 300,
          fontSize: 50,
          fontFamily: "Arial",
          fontWeight: "normal",
          align: "left",
        },
        imagePath: {
          x: 1770,
          y: 1630,
          width: 1000,
          height: 120,
          fontSize: 60,
          fontFamily: "Arial",
          fontWeight: "normal",
          align: "center",
          color: "#ffffff",
        },
        userImage: {
          x: 1595,
          y: 200,
          width: 1375,
          height: 1300,
        },
      },
    },
    Modern: {
        background: `${base}/images/infograph_templates/templates/Infographic2_Template.jpg`,
        baseWidth: 1600,
        baseHeight: 900,
        zones: {
          title: {
            x: 870,
            y: 80,
            width: 650,
            height: 200,
            fontSize: 110,
            fontFamily: "Arial",
            fontWeight: "bold",
            align: "left",
          },
          location: {
            x: 980,
            y: 330,
            width: 480,
            height: 60,
            fontSize: 22,
            fontFamily: "Arial",
            fontWeight: "normal",
            align: "left",
          },
          dateDuration: {
            x: 1160,
            y: 330,
            width: 300,
            height: 60,
            fontSize: 22,
            fontFamily: "Arial",
            fontWeight: "normal",
            align: "left",
          },
          overallStory: {
            x: 890,
            y: 450,
            width: 680,
            height: 220,
            fontSize: 50,
            fontFamily: "Arial",
            fontWeight: "normal",
            align: "left",
          },
          callToAction: {
            x: 990,
            y: 770,
            width: 590,
            height: 100,
            fontSize: 40,
            fontFamily: "Arial",
            fontWeight: "bold",
            align: "left",
          },
          warming: {
            x: 990,
            y: 680,
            width: 590,
            height: 80,
            fontSize: 40,
            fontFamily: "Arial",
            fontWeight: "bold",
          },
          userImage: {
            x: 30,
            y: 60,
            width: 800,
            height: 800,
          },
        },
      },
    Infographic3: {
      background: `${base}/images/infograph_templates/templates/Infographic3_Template.jpg`,
      baseWidth: 1600,
      baseHeight: 1050,
      zones: {
        userImage: { x: 35, y: 656, width: 769, height: 340 },
        title: { x: 156, y: 15, width: 1395, height: 99, fontSize: 44, fontFamily: "Arial", fontWeight: "normal", align: "left" },
        location: { x: 351, y: 258, width: 453, height: 147, fontSize: 42, fontFamily: "Arial", fontWeight: "normal", align: "left" },
        date: { x: 40, y: 137, width: 1514, height: 50, fontSize: 42, fontFamily: "Arial", fontWeight: "normal", align: "left" },
        warming: { x: 182, y: 480, width: 426, height: 109, fontSize: 28, fontFamily: "Arial", fontWeight: "normal", align: "left" },
        callToAction: { x: 744, y: 479, width: 340, height: 111, fontSize: 28, fontFamily: "Arial", fontWeight: "normal", align: "left" },
        dateDuration: { x: 1238, y: 480, width: 309, height: 108, fontSize: 32, fontFamily: "Arial", fontWeight: "normal", align: "left" },
        overallStory: { x: 804, y: 665, width: 742, height: 313, fontSize: 28, fontFamily: "Arial", fontWeight: "normal", align: "left" },
        imagePath: { x: 31, y: 998, width: 1526, height: 39, fontSize: 24, fontFamily: "Arial", fontWeight: "normal", align: "left" },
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

export type TextZone = {
    x: number;
    y: number;
    width: number;
    height: number;
    fontSize?: number;
    fontFamily?: string;
    fontWeight?: string;
    align?: "left" | "center" | "right";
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
  
  export type TemplateLayout = {
    background: string;
    baseWidth: number;
    baseHeight: number;
    zones: TemplateZones;
  };
export const templateLayouts: Record<string, TemplateLayout>    = {
    Original: {
      background: "/images/infograph_templates/templates/Infographic1_Template.jpg",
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
        background: "/images/infograph_templates/templates/Infographic2_Template.jpg",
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
  };
  
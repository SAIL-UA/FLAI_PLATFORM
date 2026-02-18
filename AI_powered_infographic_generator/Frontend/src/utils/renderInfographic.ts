import type { TemplateLayout, TemplateZones, TextZone } from "../components/InfographicLayouts/templateLayout";

export interface InfographicTestData {
  title: string;
  location: string;
  warming: string;
  callToAction: string;
  dateDuration: string;
  overallStory: string;
  date?: string;
  imagePath?: string;
  source?: string;
  emergencyContact?: string;
  userImageUrl?: string;
}

function wrapTextToFitBox(
  ctx: CanvasRenderingContext2D,
  text: string,
  x: number,
  y: number,
  maxWidth: number,
  maxHeight: number,
  fontFamily: string = "Arial",
  fontWeight: string = "normal",
  maxFontSize: number = 80,
  minFontSize: number = 10,
  color: string = "#000000",
  align: "left" | "center" | "right" | "justify" = "left",
  verticalAlign: "top" | "middle" | "bottom" = "top"
) {
  let fontSize = maxFontSize;
  const lineHeightMultiplier = 1.25;
  let lineHeight = fontSize * lineHeightMultiplier;
  let lines: string[] = [];

  const getLines = (size: number): string[] => {
    ctx.font = `${fontWeight} ${size}px ${fontFamily}`;
    const words = text.split(" ");
    const result: string[] = [];
    let line = "";

    words.forEach((word) => {
      const testLine = line + word + " ";
      const testWidth = ctx.measureText(testLine).width;
      if (testWidth > maxWidth && line) {
        result.push(line.trim());
        line = word + " ";
      } else {
        line = testLine;
      }
    });

    if (line) result.push(line.trim());
    return result;
  };

  const verticalPadding = 0.15;
  const usableHeight = maxHeight * (1 - 2 * verticalPadding);

  while (fontSize >= minFontSize) {
    lineHeight = fontSize * lineHeightMultiplier;
    lines = getLines(fontSize);
    const totalHeight = lines.length * lineHeight;

    if (totalHeight <= usableHeight) {
      break;
    }

    fontSize -= 1;
  }

  ctx.font = `${fontWeight} ${fontSize}px ${fontFamily}`;
  ctx.fillStyle = color;

  const contentHeight = lines.length * lineHeight;
  let firstLineBaseline: number;
  if (verticalAlign === "top") {
    firstLineBaseline = y + maxHeight * verticalPadding + fontSize * 0.85;
  } else if (verticalAlign === "bottom") {
    firstLineBaseline = y + maxHeight - maxHeight * verticalPadding - contentHeight + fontSize * 0.85;
  } else {
    firstLineBaseline = y + (maxHeight - contentHeight) / 2 + fontSize * 0.85;
  }

  lines.forEach((line, i) => {
    const lineY = firstLineBaseline + i * lineHeight;
    const lineWidth = ctx.measureText(line).width;

    if (align === "justify") {
      const words = line.split(" ").filter(Boolean);
      if (words.length <= 1) {
        ctx.fillText(line, x, lineY);
        return;
      }
      const totalWordWidth = words.reduce((sum, w) => sum + ctx.measureText(w).width, 0);
      const gap = (maxWidth - totalWordWidth) / (words.length - 1);
      let curX = x;
      words.forEach((word) => {
        ctx.fillText(word, curX, lineY);
        curX += ctx.measureText(word).width + gap;
      });
    } else {
      let drawX = x;
      if (align === "center") drawX = x + (maxWidth - lineWidth) / 2;
      else if (align === "right") drawX = x + maxWidth - lineWidth;
      ctx.fillText(line, drawX, lineY);
    }
  });
}

function formatImageName(imagePath: string): string {
  if (!imagePath) return "Unknown Image";
  const fileName = imagePath.split("\\").pop()?.split("/").pop() || "";
  const fileWithoutExtension = fileName.replace(/\.\w+$/, "");
  const yearMatch = fileWithoutExtension.match(/^(\d{4})_(.*)/);
  if (yearMatch) {
    const [, year, rest] = yearMatch;
    const restClean = rest.replace(/_\d+$/, "");
    return `${restClean.replace(/_/g, " ")} (${year})`;
  }
  return fileWithoutExtension.replace(/_/g, " ");
}

/**
 * Renders an infographic to the given canvas using the provided template and data.
 * Resolves when the image is fully drawn (after background and optional user image load).
 */
export function renderInfographicToCanvas(
  canvas: HTMLCanvasElement,
  template: TemplateLayout,
  data: InfographicTestData
): Promise<void> {
  return new Promise((resolve, reject) => {
    const ctx = canvas.getContext("2d");
    if (!ctx) {
      reject(new Error("Could not get canvas context"));
      return;
    }

    const outputWidth = template.baseWidth;
    const outputHeight = template.baseHeight;
    canvas.width = outputWidth;
    canvas.height = outputHeight;
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    const templateImg = new Image();
    templateImg.crossOrigin = "anonymous";
    templateImg.src = template.background;

    const drawTextOverlay = () => {
      const drawText = (zoneName: keyof TemplateZones, text: string) => {
        const zone = template.zones[zoneName] as TextZone | undefined;
        if (!zone) return;

        wrapTextToFitBox(
          ctx,
          text,
          zone.x,
          zone.y,
          zone.width,
          zone.height,
          zone.fontFamily || "Arial",
          zone.fontWeight || "normal",
          zone.fontSize || 40,
          10,
          zone.color || "#000000",
          zone.align || "left",
          zone.verticalAlign || "top"
        );
      };

      const formattedDate =
        data.date ||
        `${new Date().getMonth() + 1}/${new Date().getDate()}/${new Date().getFullYear().toString().slice(-2)}`;

      drawText("title", data.title || "Untitled");
      drawText("location", data.location || "Unknown Location");
      if (template.zones.date) drawText("date", formattedDate);
      drawText("warming", data.warming || "No warning available");
      drawText("callToAction", data.callToAction || "No call to action");
      drawText("dateDuration", data.dateDuration || "No date provided");
      drawText("overallStory", data.overallStory || "No story available");

      if (template.zones.imagePath && data.imagePath !== undefined) {
        drawText("imagePath", data.imagePath ? formatImageName(data.imagePath) : "");
      }

      if (template.zones.source) {
        drawText("source", data.source || "");
      }
      if (template.zones.emergencyContact) {
        drawText("emergencyContact", data.emergencyContact || "");
      }

      resolve();
    };

    templateImg.onload = () => {
      ctx.drawImage(templateImg, 0, 0, outputWidth, outputHeight);

      if (data.userImageUrl && template.zones.userImage) {
        const img = new Image();
        img.crossOrigin = "anonymous";
        img.src = data.userImageUrl;
        img.onload = () => {
          const uz = template.zones.userImage;
          ctx.drawImage(img, uz.x, uz.y, uz.width, uz.height);
          drawTextOverlay();
        };
        img.onerror = () => drawTextOverlay();
      } else {
        drawTextOverlay();
      }
    };

    templateImg.onerror = () => {
      reject(new Error(`Template failed to load: ${template.background}`));
    };
  });
}

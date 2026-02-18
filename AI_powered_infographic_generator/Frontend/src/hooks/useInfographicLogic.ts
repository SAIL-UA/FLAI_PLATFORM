import { useState, useEffect, useRef } from "react";
import { useNavigate } from "react-router-dom";
import { api } from "../utils/api";
import { getTemplateLayouts, TemplateZones, TextZone } from "../components/InfographicLayouts/templateLayout";

export const useInfographicLogic = () => {
  const navigate = useNavigate();
  const [isOpen, setIsOpen] = useState<boolean>(
    localStorage.getItem("sidebarOpen") === "true"
  );
  const [loading, setLoading] = useState(false);
  const [showModal, setShowModal] = useState(false);
  const [generatedText, setGeneratedText] = useState<string>("");
  const [generatedImage, setGeneratedImage] = useState<string | undefined>();
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const hiddenCanvasRef = useRef<HTMLCanvasElement>(
    document.createElement("canvas")
  );
  const [selectedTemplate, setSelectedTemplate] = useState<string>("");
  const [floodStatus] = useState<"before" | "during" | "after">("before");

  const [formData, setFormData] = useState({
    title: "",
    location: "",
    language: "",
    floodDates: "",
    targetAudience: "",
    socioEconomicInfo: "",
    warning: "",
    actionCall: "",
  });

  const [errors, setErrors] = useState({
    title: false,
    location: false,
    language: false,
    floodDates: false,
  });

  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      navigate("/login");
    }
  }, [navigate]);

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  const updateFormData = (field: keyof typeof formData, value: string) => {
    setFormData((prev) => ({
      ...prev,
      [field]: value,
    }));

    setErrors((prev) => ({
      ...prev,
      [field]: value.trim() === "",
    }));
  };

  const isFormValid = () => {
    const newErrors = {
      title: formData.title.trim() === "",
      location: formData.location.trim() === "",
      language: formData.language.trim() === "",
      floodDates: formData.floodDates.trim() === "",
    };

    setErrors(newErrors);
    return !Object.values(newErrors).includes(true);
  };

  const handleGenerate = () => {
    if (!isFormValid()) {
      alert("Please fill out all important fields before proceeding.");
      return;
    }

    const formattedData = {
      title: formData.title.trim(),
      location: formData.location.trim(),
      language: formData.language.trim(),
      floodDates: formData.floodDates.trim(),
      targetAudience: formData.targetAudience.trim() || "",
      socioEconomicInfo: formData.socioEconomicInfo.trim() || "",
      warning: formData.warning.trim() || "",
      actionCall: formData.actionCall.trim() || "",
    };

    console.log("Sending API Request:", JSON.stringify(formattedData, null, 2));

    setLoading(true);

    api
      .post("/api/generate_infographic", formattedData)
      .then((response) => {
        console.log("API Response:", response.data);

        const base = (import.meta.env.BASE_URL || "/").replace(/\/$/, "") || "";
        const imageUrl = response.data["photo URL"]
          ? `${base}/images/flood/${response.data["photo URL"]}`
          : "https://picsum.photos/1300/1300";

        const constructedText = `
          Warming: ${response.data.Warming}\n
          Call to Action: ${response.data["Call to Action"]}\n
          Date/Duration: ${response.data["Date/Duration"]}\n
          Story: ${response.data["Overall story"]}\n
          Source: ${response.data.Source || ""}\n
          Emergency Contact: ${response.data["Emergency Contact"] || ""}
        `;

        if (constructedText.trim() !== "") {
          setGeneratedText(constructedText);
          setGeneratedImage(imageUrl);

          generateInfographic(
            {
              Warming: response.data.Warming,
              "Call to Action": response.data["Call to Action"],
              "Date/Duration": response.data["Date/Duration"],
              "Overall story": response.data["Overall story"],
              Source: response.data.Source,
              "Emergency Contact": response.data["Emergency Contact"],
            },
            formData.title,
            formData.location,
            imageUrl
          );

          setShowModal(true);
        } else {
          alert("No text available from API.");
        }
      })
      .catch((error) => {
        console.error("Error fetching API:", error);
        alert("Failed to generate infographic. Please try again.");
      })
      .finally(() => {
        setLoading(false);
      });
  };

  const generateInfographic = (
    apiResponse: {
      Warming?: string;
      "Call to Action"?: string;
      "Date/Duration"?: string;
      "Overall story"?: string;
      Source?: string;
      "Emergency Contact"?: string;
    },
    userTitle: string,
    location: string,
    generatedImage?: string
  ) => {
    const {
      Warming = "No warning available",
      "Call to Action": callToAction = "No call to action",
      "Date/Duration": dateDuration = "No date provided",
      "Overall story": overallStory = "No story available",
      Source: source = "",
      "Emergency Contact": emergencyContact = "",
    } = apiResponse;
  
    if (!hiddenCanvasRef.current) {
      console.error("Canvas reference is missing!");
      return;
    }
  
    const canvas = hiddenCanvasRef.current;
    const ctx = canvas.getContext("2d");
    if (!ctx) {
      console.error("Unable to get canvas context!");
      return;
    }
  
    const layouts = getTemplateLayouts();
    const template = layouts[selectedTemplate];
    if (!template) {
      console.error("Selected template not found!");
      return;
    }

    // Use template's exact dimensions so the full design (including grey/border areas) is used with no letterboxing
    const OUTPUT_WIDTH = template.baseWidth;
    const OUTPUT_HEIGHT = template.baseHeight;

    canvas.width = OUTPUT_WIDTH;
    canvas.height = OUTPUT_HEIGHT;
    ctx.fillStyle = "#ffffff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
  
    const templateImg = new Image();
    templateImg.crossOrigin = "anonymous";
    templateImg.src = template.background;
  
    templateImg.onload = () => {
      // Draw full template at 1:1 so all defined areas (including grey) are used
      ctx.drawImage(templateImg, 0, 0, OUTPUT_WIDTH, OUTPUT_HEIGHT);
  
      if (generatedImage) {
        const img = new Image();
        img.crossOrigin = "anonymous";
        img.src = generatedImage;
  
        img.onload = () => {
          const userImageZone = template.zones.userImage;
          ctx.drawImage(
            img,
            userImageZone.x,
            userImageZone.y,
            userImageZone.width,
            userImageZone.height
          );
  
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
  
          // Todays Date
          const today = new Date();
          const formattedDate = `${
            today.getMonth() + 1
          }/${today.getDate()}/${today.getFullYear().toString().slice(-2)}`;
  
          // Draw all text elements
          drawText("title", userTitle || "Untitled");
          drawText("location", location || "Unknown Location");
          if (template.zones.date) drawText("date", formattedDate);
          drawText("warming", Warming);
          drawText("callToAction", callToAction);
          drawText("dateDuration", dateDuration);
          drawText("overallStory", overallStory);
  
          if (template.zones.imagePath) {
            const formattedTPath = formatImageName(generatedImage);
            drawText("imagePath", formattedTPath);
          }

          if (template.zones.source) {
            drawText("source", source);
          }
          if (template.zones.emergencyContact) {
            drawText("emergencyContact", emergencyContact);
          }
  
          console.log("Infographic Successfully Rendered!");
  
          // Update visible canvas
          requestAnimationFrame(() => {
            if (canvasRef.current && hiddenCanvasRef.current) {
              const visibleCanvas = canvasRef.current;
              const hiddenCanvas = hiddenCanvasRef.current;
  
              const ctx = visibleCanvas.getContext("2d");
              if (!ctx) {
                console.error("Unable to get context for visible canvas!");
                return;
              }
  
              // Scale for display while maintaining aspect ratio
              const displayScale = Math.min(
                window.innerWidth / hiddenCanvas.width,
                window.innerHeight / hiddenCanvas.height
              ) * 0.9;
  
              visibleCanvas.width = hiddenCanvas.width * displayScale;
              visibleCanvas.height = hiddenCanvas.height * displayScale;
  
              ctx.imageSmoothingEnabled = true;
              ctx.drawImage(
                hiddenCanvas,
                0, 0, hiddenCanvas.width, hiddenCanvas.height,
                0, 0, visibleCanvas.width, visibleCanvas.height
              );
            }
  
            setShowModal(true);
          });
        };
  
        img.onerror = () => {
          console.error("Generated Image Failed to Load:", generatedImage);
        };
      } else {
        console.error("No generated image available.");
      }
    };
  
    templateImg.onerror = () => {
      console.error("Template Failed to Load:", template.background);
      alert(`Template failed to load. Check the URL: ${template.background}`);
    };
  };

  const formatImageName = (imagePath: string): string => {
    if (!imagePath) return "Unknown Image";
    const fileName = imagePath.split("\\").pop()?.split("/").pop() || "";

    let fileWithoutExtension = fileName.replace(/\.\w+$/, "");

    const yearMatch = fileWithoutExtension.match(/^(\d{4})_(.*)/);
    if (yearMatch) {
      let [, year, rest] = yearMatch;
      rest = rest.replace(/_\d+$/, "");
      return `${rest.replace(/_/g, " ")} (${year})`;
    }

    return fileWithoutExtension.replace(/_/g, " ");
  };

  const wrapTextToFitBox = (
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
  ) => {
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
  };

  const downloadInfographic = () => {
    if (!canvasRef.current) return;
    const link = document.createElement("a");
    link.href = canvasRef.current.toDataURL("image/png");
    link.download = "infographic.png";
    link.click();
  };

  const handleTemplateSelection = (templateName: string) => {
    if (getTemplateLayouts()[templateName]) {
      setSelectedTemplate(templateName);
    } else {
      console.error(`Template ${templateName} not found`);
    }
  };

  useEffect(() => {
    if (!showModal || !canvasRef.current || !hiddenCanvasRef.current) return;

    const visibleCanvas = canvasRef.current;
    const hiddenCanvas = hiddenCanvasRef.current;

    const ctx = visibleCanvas.getContext("2d");
    if (!ctx) {
      console.error("Unable to get context for visible canvas!");
      return;
    }

    visibleCanvas.width = hiddenCanvas.width;
    visibleCanvas.height = hiddenCanvas.height;
    ctx.drawImage(hiddenCanvas, 0, 0);
  }, [showModal]);

  return {
    isOpen,
    setIsOpen,
    loading,
    setLoading,
    showModal,
    setShowModal,
    generatedText,
    generatedImage,
    canvasRef,
    hiddenCanvasRef,
    selectedTemplate,
    floodStatus,
    formData,
    errors,
    handleLogout,
    updateFormData,
    handleGenerate,
    handleTemplateSelection,
    downloadInfographic,
  };
};
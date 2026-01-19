import { useRef, useEffect, useState } from "react";
import mapboxgl from "mapbox-gl";
import "mapbox-gl/dist/mapbox-gl.css";

mapboxgl.accessToken = import.meta.env.VITE_MAPBOX_TOKEN as string;

interface ResizableMapProps {
  onSelect: (countyName: string, data: Record<string, any>) => void;
}

export default function ResizableMap({ onSelect }: ResizableMapProps) {
  const mapContainerRef = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<mapboxgl.Map | null>(null);
  const [visibleWidth, setVisibleWidth] = useState(400);
  const [selectedId, setSelectedId] = useState<string | null>(null);
  const [isDragging, setIsDragging] = useState(false);
  const [startX, setStartX] = useState(0);
  const [startWidth, setStartWidth] = useState(400);

  const layerId = "landcover_counties_texas";
  const highlightLayerId = "highlight";

  useEffect(() => {
    if (!mapContainerRef.current || mapRef.current) return;

    const map = new mapboxgl.Map({
      container: mapContainerRef.current,
      style: "mapbox://styles/fjgutierrez/cm9wytkqp00or01qt2xrl7tfw",
      center: [-99.5, 31.5],
      zoom: 5,
      projection: "mercator",
    });

    mapRef.current = map;

    map.on("load", () => {
      requestAnimationFrame(() => map.resize());

      const baseLayer = map.getStyle().layers.find((l) => l.id === layerId);
      if (!baseLayer) {
        console.error(`Layer ${layerId} not found.`);
        return;
      }

      const sourceId = (baseLayer as any).source;
      const sourceLayer = (baseLayer as any)["source-layer"];

      if (!map.getLayer(highlightLayerId)) {
        map.addLayer(
          {
            id: highlightLayerId,
            type: "fill",
            source: sourceId,
            "source-layer": sourceLayer,
            paint: {
              "fill-color": "#3b82f6",
              "fill-opacity": 0.6,
              "fill-outline-color": "#1e40af",
            },
            filter: ["==", "County Name", ""],
          },
          layerId
        );
      }

      map.on("mouseenter", layerId, () => {
        map.getCanvas().style.cursor = "pointer";
      });

      map.on("mouseleave", layerId, () => {
        map.getCanvas().style.cursor = "";
      });

      map.on("click", layerId, (e) => {
        const feature = e.features?.[0];
        if (!feature || !feature.properties) return;

        const props = feature.properties;
        const countyName = props["County Name"];
        if (typeof countyName === "string") {
          setSelectedId(countyName);
          onSelect(countyName, props);
        }

        new mapboxgl.Popup({ offset: 12 })
          .setLngLat(e.lngLat)
          .setHTML(
            `<strong>${countyName}</strong><br/>
            <div style="font-size: 0.85rem; max-height: 200px; overflow-y: auto;">
              ${Object.entries(props)
                .filter(([k]) => k !== "County Name")
                .map(([k, v]) => {
                  const val = typeof v === "number" ? v.toFixed(3) : v;
                  return `<div><strong>${k}:</strong> ${val}</div>`;
                })
                .join("")}
            </div>`
          )
          .addTo(map);
      });
    });
  }, []);

  useEffect(() => {
    const map = mapRef.current;
    if (map && map.getLayer(highlightLayerId)) {
      map.setFilter(highlightLayerId, ["==", "County Name", selectedId ?? ""]);
    }
  }, [selectedId]);
  useEffect(() => {
    const map = mapRef.current;
    if (map) {
      map.resize();
    }
  }, [visibleWidth]);

  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (!isDragging) return;
      const dx = startX - e.clientX;
      const newWidth = Math.min(
        Math.max(startWidth + dx, 200),
        window.innerWidth * 0.6
      );
      setVisibleWidth(newWidth);
    };

    const stopDragging = () => {
      setIsDragging(false);
      document.body.style.userSelect = "";
    };

    if (isDragging) {
      document.body.style.userSelect = "none";
    }

    window.addEventListener("mousemove", handleMouseMove);
    window.addEventListener("mouseup", stopDragging);
    return () => {
      window.removeEventListener("mousemove", handleMouseMove);
      window.removeEventListener("mouseup", stopDragging);
      document.body.style.userSelect = "";
    };
  }, [isDragging, startX, startWidth]);

  const startResize = (e: React.MouseEvent) => {
    setIsDragging(true);
    setStartX(e.clientX);
    setStartWidth(visibleWidth);
  };

  return (
    <div
      style={{
        width: visibleWidth,
        height: "100%",
        overflow: "hidden",
        maxWidth: "100vw",
      }}
      className="relative max-w-[100vw] min-w-[200px]"
    >
      <div
        ref={mapContainerRef}
        style={{ width: "100%", height: "100%", position: "relative" }}
      />
      <div
        onMouseDown={startResize}
        className="absolute top-0 left-0 h-full w-2 cursor-col-resize bg-gray-300 hover:bg-gray-400 dark:bg-gray-700 dark:hover:bg-gray-600 flex items-center justify-center z-50"
      >
        <span className="text-gray-500 text-xs rotate-90 select-none pointer-events-none">
          ⠿
        </span>
      </div>
    </div>
  );
}

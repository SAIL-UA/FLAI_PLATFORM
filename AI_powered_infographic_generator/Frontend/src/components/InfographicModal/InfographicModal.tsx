import React from "react";

interface InfographicModalProps {
  showModal: boolean;
  setShowModal: (show: boolean) => void;
  setLoading: (loading: boolean) => void;
  downloadInfographic: () => void;
  canvasRef: React.RefObject<HTMLCanvasElement>;
  resetStep: () => void;
}

const InfographicModal = ({
  showModal,
  setShowModal,
  setLoading,
  downloadInfographic,
  canvasRef,
  resetStep,
}: InfographicModalProps) => {
  if (!showModal) return null;

  return (
    <div className="fixed inset-0 flex items-center justify-center bg-gray-900 bg-opacity-50 z-50">
      <div className="bg-white p-8 rounded-lg shadow-lg max-w-4xl w-full mx-4 text-center">
        <h2 className="text-2xl font-bold mb-4">Generated Infographic</h2>
        <canvas
          ref={canvasRef}
          className="mt-4 max-w-full h-auto rounded-lg shadow-md"
          style={{ display: "block", marginLeft: "auto", marginRight: "auto" }}
        />

        <div className="mt-6 flex justify-between">
          <button
            onClick={() => {
              setShowModal(false);
              setLoading(false);
              resetStep();
            }}
            className="px-8 py-3 bg-gray-400 text-white rounded-lg shadow-md hover:bg-gray-500"
          >
            Close
          </button>
          <button
            onClick={downloadInfographic}
            className="px-8 py-3 bg-blue-500 text-white rounded-lg shadow-md hover:bg-blue-600"
          >
            Download
          </button>
        </div>
      </div>
    </div>
  );
};

export default InfographicModal;

import { useState, ReactNode } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { CircleHelp } from "lucide-react";

type HelpOverlayProps = {
  children: ReactNode;
};

export function HelpOverlay({ children }: HelpOverlayProps) {
  const [open, setOpen] = useState(false);

  return (
    <>
      {/* Floating help button */}
      <button
        onClick={() => setOpen(true)}
        className="fixed bottom-6 right-6 z-50 bg-gray-700 text-white p-3 rounded-full shadow-md hover:bg-gray-600"
        title="Help"
      >
        <CircleHelp />
      </button>

      <AnimatePresence>
        {open && (
          <motion.div
            className="fixed inset-0 z-50 flex items-center justify-center backdrop-blur-md bg-black/10"
            onClick={() => setOpen(false)}
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
          >
            <motion.div
              className="bg-white rounded-lg shadow-xl max-w-lg w-full p-6 text-gray-800 relative mx-4 md:mx-0"
              onClick={(e) => e.stopPropagation()}
              initial={{ scale: 0.95, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              exit={{ scale: 0.95, opacity: 0 }}
              transition={{ duration: 0.2 }}
            >
              <button
                onClick={() => setOpen(false)}
                className="absolute top-2 right-2 text-gray-500 hover:text-gray-800"
                title="Close"
              >
                ✕
              </button>
              <div className="text-sm">{children}</div>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}

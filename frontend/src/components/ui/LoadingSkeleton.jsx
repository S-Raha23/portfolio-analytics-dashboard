import { motion } from "framer-motion";

const LoadingSkeleton = () => {
  return (
    <motion.div
      animate={{ opacity: [0.4, 1, 0.4] }}
      transition={{ repeat: Infinity, duration: 1.5 }}
      style={{ padding: "24px" }}
    >
      <div style={{ height: "32px", width: "200px", background: "#e5e7eb", borderRadius: "6px" }} />
      <div style={{ marginTop: "24px", height: "300px", background: "#e5e7eb", borderRadius: "8px" }} />
      <div style={{ marginTop: "24px", height: "300px", background: "#e5e7eb", borderRadius: "8px" }} />
    </motion.div>
  );
};

export default LoadingSkeleton;

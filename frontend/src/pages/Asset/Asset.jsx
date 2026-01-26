import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { fetchOHLCData } from "../../services/api";
import AssetPriceChart from "../../charts/AssetPriceChart";
import AnimatedPage from "../../components/layout/AnimatedPage";
import LoadingSkeleton from "../../components/ui/LoadingSkeleton";

const Asset = () => {
  const { ticker } = useParams();
  const [data, setData] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      const ohlc = await fetchOHLCData();
      const filtered = ohlc.filter((row) => row.ticker === ticker);
      setData(filtered);
      setLoading(false);
    };

    loadData();
  }, [ticker]);

  if (loading) return <LoadingSkeleton />;

  return (
    <AnimatedPage>
      <div style={{ padding: "24px" }}>
        <h1>{ticker} – Price History</h1>

        <div style={{ marginTop: "32px" }}>
          <AssetPriceChart data={data} ticker={ticker} />
        </div>
      </div>
    </AnimatedPage>
  );
};

export default Asset;

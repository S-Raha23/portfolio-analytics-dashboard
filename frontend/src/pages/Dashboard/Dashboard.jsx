import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import {
    fetchPortfolioMetrics,
    fetchAssetContribution,
} from "../../services/api";

import PortfolioValueChart from "../../charts/PortfolioValueChart";
import AssetWeightPie from "../../charts/AssetWeightPie";
import AssetContributionBar from "../../charts/AssetContributionBar";

import AnimatedPage from "../../components/layout/AnimatedPage";
import LoadingSkeleton from "../../components/ui/LoadingSkeleton";

const Dashboard = () => {
    const [metrics, setMetrics] = useState([]);
    const [contribution, setContribution] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const loadData = async () => {
            try {
                const metricsData = await fetchPortfolioMetrics();
                const contributionData = await fetchAssetContribution();

                setMetrics(metricsData);
                setContribution(contributionData);
            } catch {
                setError("Failed to load portfolio data");
            } finally {
                setLoading(false);
            }
        };

        loadData();
    }, []);

    if (loading) return <LoadingSkeleton />;

    if (error)
        return (
            <div className="page-container">
                <div className="card" style={{ color: "red" }}>
                    {error}
                </div>
            </div>
        );

    const latest = metrics[metrics.length - 1];

    const contributionByAsset = Object.values(
        contribution.reduce((acc, curr) => {
            if (!acc[curr.ticker]) {
                acc[curr.ticker] = {
                    ticker: curr.ticker,
                    contribution: 0,
                    weight: curr.weight,
                };
            }
            acc[curr.ticker].contribution += curr.contribution || 0;
            return acc;
        }, {})
    );

    return (
        <AnimatedPage>
            <div className="page-container">
                <h1>Portfolio Dashboard</h1>

                <div className="dashboard-grid">
                    {/* LEFT / MAIN */}
                    <div className="card-stack sticky-panel">

                        {/* Summary */}
                        <div className="card">
                            <div className="metric-label">Latest Portfolio Value</div>
                            <div className="metric-value">
                                ₹ {latest.portfolio_value.toLocaleString("en-IN", { maximumFractionDigits: 2 })}
                            </div>

                        </div>

                        {/* Portfolio Chart */}
                        <div className="card">
                            <h3>5-Year Portfolio Performance</h3>
                            <div className="chart-container">
                                <PortfolioValueChart data={metrics} />
                            </div>
                        </div>
                    </div>

                    {/* RIGHT / INSIGHTS */}
                    <div className="card-stack sticky-panel">

                        <div className="card">
                            <h3>Asset Weights</h3>
                            <AssetWeightPie data={contributionByAsset} />
                        </div>

                        <div className="card">
                            <h3>Return Contribution</h3>
                            <AssetContributionBar data={contributionByAsset} />
                        </div>

                        <div className="card">
                            <h3>Explore Assets</h3>

                            <div className="asset-list">
                                {contributionByAsset.map((asset) => (
                                    <div
                                        key={asset.ticker}
                                        className="asset-list-item"
                                    >
                                        <Link to={`/asset/${asset.ticker}`}>
                                            {asset.ticker}
                                        </Link>
                                    </div>
                                ))}
                            </div>
                        </div>

                    </div>
                </div>
            </div>
        </AnimatedPage>
    );
};

export default Dashboard;

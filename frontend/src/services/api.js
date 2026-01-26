import axios from "axios";

const BASE_URL = "https://spring-street-assignment.onrender.com";

export const fetchPortfolioMetrics = async () => {
  const response = await axios.get(`${API_BASE_URL}/portfolio/metrics`);
  return response.data;
};

export const fetchAssetContribution = async () => {
  const response = await axios.get(`${API_BASE_URL}/portfolio/contribution`);
  return response.data;
};

export const fetchOHLCData = async () => {
  const response = await axios.get(`${API_BASE_URL}/market/ohlc`);
  return response.data;
};

import React, { useState, useEffect } from 'react';
import api from '../utils/api';
import toast from 'react-hot-toast';
import {
  DollarSign,
  Package,
  Users,
  ShoppingCart,
  TrendingUp,
  AlertTriangle,
  ArrowUpRight,
  ArrowDownRight,
} from 'lucide-react';
import {
  LineChart,
  Line,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer,
} from 'recharts';

const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [salesData, setSalesData] = useState([]);
  const [topProducts, setTopProducts] = useState([]);
  const [recentSales, setRecentSales] = useState([]);
  const [lowStock, setLowStock] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const [statsRes, salesRes, topProductsRes, recentSalesRes, lowStockRes] =
        await Promise.all([
          api.get('/dashboard/stats/'),
          api.get('/dashboard/sales-over-time/?period=monthly'),
          api.get('/dashboard/top-products/?limit=5'),
          api.get('/dashboard/recent-sales/?limit=5'),
          api.get('/dashboard/low-stock/?limit=5'),
        ]);

      setStats(statsRes.data);
      setSalesData(salesRes.data);
      setTopProducts(topProductsRes.data);
      setRecentSales(recentSalesRes.data);
      setLowStock(lowStockRes.data);
    } catch (error) {
      toast.error('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="flex items-center justify-center h-64">Loading...</div>;
  }

  const COLORS = ['#0ea5e9', '#0369a1', '#075985', '#0c4a6e', '#0284c7'];

  const StatCard = ({ title, value, icon: Icon, trend, color }) => (
    <div className="card">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-medium text-gray-600">{title}</p>
          <p className="text-2xl font-bold text-gray-900 mt-1">
            ${typeof value === 'number' ? value.toLocaleString() : value}
          </p>
          {trend && (
            <p className={`text-sm mt-1 ${trend > 0 ? 'text-green-600' : 'text-red-600'}`}>
              {trend > 0 ? <ArrowUpRight className="inline w-4 h-4" /> : <ArrowDownRight className="inline w-4 h-4" />}
              {Math.abs(trend)}%
            </p>
          )}
        </div>
        <div className={`p-3 rounded-lg ${color}`}>
          <Icon className="w-6 h-6 text-white" />
        </div>
      </div>
    </div>
  );

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600">Overview of your business performance</p>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard
          title="Total Revenue"
          value={stats?.sales?.total_revenue || 0}
          icon={DollarSign}
          color="bg-green-500"
          trend={12}
        />
        <StatCard
          title="Total Sales"
          value={stats?.sales?.total_count || 0}
          icon={ShoppingCart}
          color="bg-blue-500"
          trend={8}
        />
        <StatCard
          title="Total Products"
          value={stats?.inventory?.total_products || 0}
          icon={Package}
          color="bg-purple-500"
        />
        <StatCard
          title="Total Customers"
          value={stats?.customers?.total || 0}
          icon={Users}
          color="bg-orange-500"
          trend={15}
        />
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Sales Over Time */}
        <div className="card">
          <h2 className="text-lg font-semibold mb-4">Sales Over Time</h2>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={salesData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="total" stroke="#0ea5e9" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Top Products */}
        <div className="card">
          <h2 className="text-lg font-semibold mb-4">Top Products</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={topProducts}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="product__name" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="total_quantity" fill="#0ea5e9" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Tables Row */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Sales */}
        <div className="card">
          <h2 className="text-lg font-semibold mb-4">Recent Sales</h2>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b">
                  <th className="text-left py-2 px-3 text-sm font-medium text-gray-600">Invoice</th>
                  <th className="text-left py-2 px-3 text-sm font-medium text-gray-600">Customer</th>
                  <th className="text-left py-2 px-3 text-sm font-medium text-gray-600">Total</th>
                </tr>
              </thead>
              <tbody>
                {recentSales.map((sale) => (
                  <tr key={sale.invoice_number} className="border-b">
                    <td className="py-2 px-3 text-sm">{sale.invoice_number}</td>
                    <td className="py-2 px-3 text-sm">{sale.customer}</td>
                    <td className="py-2 px-3 text-sm font-medium">${sale.total.toFixed(2)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        {/* Low Stock Alerts */}
        <div className="card">
          <h2 className="text-lg font-semibold mb-4 flex items-center">
            <AlertTriangle className="w-5 h-5 text-red-500 mr-2" />
            Low Stock Alerts
          </h2>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b">
                  <th className="text-left py-2 px-3 text-sm font-medium text-gray-600">Product</th>
                  <th className="text-left py-2 px-3 text-sm font-medium text-gray-600">Stock</th>
                  <th className="text-left py-2 px-3 text-sm font-medium text-gray-600">Warehouse</th>
                </tr>
              </thead>
              <tbody>
                {lowStock.map((item) => (
                  <tr key={item.product_sku} className="border-b">
                    <td className="py-2 px-3 text-sm">{item.product_name}</td>
                    <td className="py-2 px-3 text-sm text-red-600 font-medium">
                      {item.quantity} / {item.minimum_stock}
                    </td>
                    <td className="py-2 px-3 text-sm">{item.warehouse}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>

      {/* Additional Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card">
          <h3 className="text-sm font-medium text-gray-600 mb-2">Total Profit</h3>
          <p className="text-2xl font-bold text-green-600">
            ${stats?.sales?.total_profit?.toFixed(2) || 0}
          </p>
        </div>
        <div className="card">
          <h3 className="text-sm font-medium text-gray-600 mb-2">Low Stock Items</h3>
          <p className="text-2xl font-bold text-red-600">
            {stats?.inventory?.low_stock_count || 0}
          </p>
        </div>
        <div className="card">
          <h3 className="text-sm font-medium text-gray-600 mb-2">Total Employees</h3>
          <p className="text-2xl font-bold text-blue-600">
            {stats?.employees?.total || 0}
          </p>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;

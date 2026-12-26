import React, { useState, useEffect } from 'react';
import api from '../utils/api';
import toast from 'react-hot-toast';
import { Plus, Edit, Trash2, Search, Filter, Warehouse, AlertTriangle } from 'lucide-react';

const Inventory = () => {
  const [stocks, setStocks] = useState([]);
  const [warehouses, setWarehouses] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedWarehouse, setSelectedWarehouse] = useState('');
  const [showModal, setShowModal] = useState(false);
  const [activeTab, setActiveTab] = useState('stocks');

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [stocksRes, warehousesRes] = await Promise.all([
        api.get('/inventory/stocks/'),
        api.get('/inventory/warehouses/'),
      ]);
      setStocks(stocksRes.data.results || stocksRes.data);
      setWarehouses(warehousesRes.data.results || warehousesRes.data);
    } catch (error) {
      toast.error('Failed to load inventory data');
    } finally {
      setLoading(false);
    }
  };

  const filteredStocks = stocks.filter(
    (stock) =>
      (stock.product_name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
        stock.product_sku?.toLowerCase().includes(searchTerm.toLowerCase())) &&
      (selectedWarehouse === '' || stock.warehouse === selectedWarehouse)
  );

  const lowStockCount = stocks.filter((stock) => stock.is_low_stock).length;

  if (loading) {
    return <div className="flex items-center justify-center h-64">Loading...</div>;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Inventory</h1>
          <p className="text-gray-600">Manage stock across warehouses</p>
        </div>
        <button className="btn btn-primary flex items-center">
          <Plus className="w-4 h-4 mr-2" />
          Stock Transfer
        </button>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="card">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-600">Total Warehouses</p>
              <p className="text-2xl font-bold text-gray-900 mt-1">{warehouses.length}</p>
            </div>
            <Warehouse className="w-8 h-8 text-primary-600" />
          </div>
        </div>
        <div className="card">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-600">Total Stock Items</p>
              <p className="text-2xl font-bold text-gray-900 mt-1">{stocks.length}</p>
            </div>
            <Package className="w-8 h-8 text-blue-600" />
          </div>
        </div>
        <div className="card">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-sm font-medium text-gray-600">Low Stock Alerts</p>
              <p className="text-2xl font-bold text-red-600 mt-1">{lowStockCount}</p>
            </div>
            <AlertTriangle className="w-8 h-8 text-red-600" />
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex gap-4 border-b">
        <button
          onClick={() => setActiveTab('stocks')}
          className={`px-4 py-2 font-medium border-b-2 transition-colors ${
            activeTab === 'stocks'
              ? 'border-primary-600 text-primary-600'
              : 'border-transparent text-gray-500 hover:text-gray-700'
          }`}
        >
          Stock Levels
        </button>
        <button
          onClick={() => setActiveTab('transfers')}
          className={`px-4 py-2 font-medium border-b-2 transition-colors ${
            activeTab === 'transfers'
              ? 'border-primary-600 text-primary-600'
              : 'border-transparent text-gray-500 hover:text-gray-700'
          }`}
        >
          Transfers
        </button>
        <button
          onClick={() => setActiveTab('adjustments')}
          className={`px-4 py-2 font-medium border-b-2 transition-colors ${
            activeTab === 'adjustments'
              ? 'border-primary-600 text-primary-600'
              : 'border-transparent text-gray-500 hover:text-gray-700'
          }`}
        >
          Adjustments
        </button>
      </div>

      {/* Search and Filter */}
      <div className="card">
        <div className="flex items-center gap-4">
          <div className="relative flex-1">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5" />
            <input
              type="text"
              placeholder="Search stock..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="input pl-10"
            />
          </div>
          <select
            value={selectedWarehouse}
            onChange={(e) => setSelectedWarehouse(e.target.value)}
            className="input"
          >
            <option value="">All Warehouses</option>
            {warehouses.map((wh) => (
              <option key={wh.id} value={wh.id}>
                {wh.name}
              </option>
            ))}
          </select>
          <button className="btn btn-secondary flex items-center">
            <Filter className="w-4 h-4 mr-2" />
            Filter
          </button>
        </div>
      </div>

      {/* Stock Table */}
      {activeTab === 'stocks' && (
        <div className="card overflow-hidden">
          <table className="w-full">
            <thead>
              <tr className="border-b bg-gray-50">
                <th className="text-left py-3 px-4 text-sm font-medium text-gray-600">Product</th>
                <th className="text-left py-3 px-4 text-sm font-medium text-gray-600">SKU</th>
                <th className="text-left py-3 px-4 text-sm font-medium text-gray-600">Warehouse</th>
                <th className="text-left py-3 px-4 text-sm font-medium text-gray-600">Quantity</th>
                <th className="text-left py-3 px-4 text-sm font-medium text-gray-600">Min Stock</th>
                <th className="text-left py-3 px-4 text-sm font-medium text-gray-600">Location</th>
                <th className="text-left py-3 px-4 text-sm font-medium text-gray-600">Status</th>
              </tr>
            </thead>
            <tbody>
              {filteredStocks.map((stock) => (
                <tr key={stock.id} className="border-b hover:bg-gray-50">
                  <td className="py-3 px-4 font-medium text-gray-900">
                    {stock.product_name}
                  </td>
                  <td className="py-3 px-4 text-sm text-gray-600">{stock.product_sku}</td>
                  <td className="py-3 px-4 text-sm text-gray-600">{stock.warehouse_name}</td>
                  <td className="py-3 px-4 font-medium">{stock.quantity}</td>
                  <td className="py-3 px-4 text-sm text-gray-600">{stock.minimum_stock}</td>
                  <td className="py-3 px-4 text-sm text-gray-600">{stock.location || '-'}</td>
                  <td className="py-3 px-4">
                    {stock.is_low_stock ? (
                      <span className="px-2 py-1 text-xs font-medium rounded-full bg-red-100 text-red-800">
                        Low Stock
                      </span>
                    ) : (
                      <span className="px-2 py-1 text-xs font-medium rounded-full bg-green-100 text-green-800">
                        OK
                      </span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* Placeholder for other tabs */}
      {activeTab !== 'stocks' && (
        <div className="card text-center py-12">
          <Warehouse className="w-16 h-16 text-gray-400 mx-auto mb-4" />
          <p className="text-gray-600">
            {activeTab === 'transfers' ? 'Stock transfers will appear here' : 'Stock adjustments will appear here'}
          </p>
        </div>
      )}
    </div>
  );
};

export default Inventory;

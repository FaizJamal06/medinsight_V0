import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export const LabTrendsChart = ({ data }) => {
  if (!data || Object.keys(data).length === 0) {
    return (
      <div className="flex items-center justify-center h-64 text-muted-foreground">
        No data available for trends
      </div>
    );
  }

  // Transform data for chart - handle both old format and new aggregated format
  const biomarkers = Object.keys(data);
  const dateMap = new Map(); // Map of date -> { date, biomarker1: value, biomarker2: value, ... }
  
  biomarkers.forEach((biomarker) => {
    const values = data[biomarker];
    if (Array.isArray(values) && values.length > 0) {
      values.forEach((valueObj) => {
        // Check if this is the new format with date property
        const date = valueObj.date || valueObj.reportDate || 'Unknown';
        const value = valueObj.value !== undefined ? valueObj.value : valueObj;
        
        if (!dateMap.has(date)) {
          dateMap.set(date, { date });
        }
        dateMap.get(date)[biomarker] = typeof value === 'number' ? value : parseFloat(value) || 0;
      });
    }
  });

  // Convert map to array and sort by date
  const chartData = Array.from(dateMap.values()).sort((a, b) => {
    const dateA = new Date(a.date);
    const dateB = new Date(b.date);
    return dateA - dateB;
  });

  // If no dates found, fall back to old format
  if (chartData.length === 0) {
    biomarkers.forEach((biomarker) => {
      const values = data[biomarker];
      if (Array.isArray(values) && values.length > 0) {
        values.forEach((valueObj, index) => {
          if (!chartData[index]) {
            chartData[index] = { date: `Report ${index + 1}` };
          }
          const value = valueObj.value !== undefined ? valueObj.value : valueObj;
          chartData[index][biomarker] = typeof value === 'number' ? value : parseFloat(value) || 0;
        });
      }
    });
  }

  // Limit to most important biomarkers for readability (or allow user to select)
  const importantBiomarkers = biomarkers.filter(b => 
    ['wbc', 'rbc', 'hemoglobin', 'glucose', 'cholesterol', 'ldl', 'hdl', 'creatinine', 
     'platelets', 'alt', 'ast', 'triglycerides'].includes(b.toLowerCase())
  );
  const biomarkersToShow = importantBiomarkers.length > 0 ? importantBiomarkers.slice(0, 6) : biomarkers.slice(0, 6);

  const colors = ['#3b82f6', '#ef4444', '#10b981', '#f59e0b', '#8b5cf6', '#ec4899', '#06b6d4', '#84cc16'];

  return (
    <div className="w-full h-full">
      <ResponsiveContainer width="100%" height={400}>
        <LineChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis 
            dataKey="date" 
            angle={-45}
            textAnchor="end"
            height={80}
          />
          <YAxis />
          <Tooltip 
            formatter={(value, name) => {
              // Find the unit for this biomarker
              const biomarkerData = data[name];
              if (Array.isArray(biomarkerData) && biomarkerData.length > 0) {
                const unit = biomarkerData[0]?.unit || '';
                return [`${value} ${unit}`, name.toUpperCase()];
              }
              return [value, name.toUpperCase()];
            }}
          />
          <Legend />
          {biomarkersToShow.map((biomarker, index) => (
            <Line
              key={biomarker}
              type="monotone"
              dataKey={biomarker}
              stroke={colors[index % colors.length]}
              strokeWidth={2}
              dot={{ r: 4 }}
              name={biomarker.toUpperCase()}
            />
          ))}
        </LineChart>
      </ResponsiveContainer>
      {biomarkers.length > biomarkersToShow.length && (
        <p className="text-xs text-muted-foreground mt-2">
          Showing {biomarkersToShow.length} of {biomarkers.length} biomarkers. Select specific biomarkers to view more.
        </p>
      )}
    </div>
  );
};


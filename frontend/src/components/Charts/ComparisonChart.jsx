import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

export const ComparisonChart = ({ patientData, cohortData }) => {
  if (!patientData || Object.keys(patientData).length === 0) {
    return (
      <div className="flex items-center justify-center h-64 text-muted-foreground">
        No data available for comparison
      </div>
    );
  }

  // Transform data for comparison
  const chartData = Object.keys(patientData).map((biomarker) => {
    const patientValue = Array.isArray(patientData[biomarker])
      ? patientData[biomarker][0]?.value || patientData[biomarker][0]
      : patientData[biomarker];
    
    const cohortAvg = cohortData?.[biomarker]?.average || null;

    return {
      biomarker,
      patient: typeof patientValue === 'number' ? patientValue : 0,
      cohort: cohortAvg,
    };
  }).filter(item => item.patient > 0);

  return (
    <div className="w-full h-full">
      <ResponsiveContainer width="100%" height={400}>
        <BarChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="biomarker" />
          <YAxis />
          <Tooltip />
          <Legend />
          <Bar dataKey="patient" fill="#3b82f6" name="Patient" />
          {chartData.some(d => d.cohort !== null) && (
            <Bar dataKey="cohort" fill="#94a3b8" name="Cohort Average" />
          )}
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
};


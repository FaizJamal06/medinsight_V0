import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { patientService } from '../services/patientService';
import { reportService } from '../services/reportService';
import { useInsights } from '../hooks/useInsights';
import { LabTrendsChart } from '../components/Charts/LabTrendsChart';
import { InsightCard } from '../components/AIInsights/InsightCard';
import { ArrowLeft, Sparkles } from 'lucide-react';

export const PatientView = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [patient, setPatient] = useState(null);
  const [reports, setReports] = useState([]);
  const [selectedReport, setSelectedReport] = useState(null);
  const [allReportsData, setAllReportsData] = useState([]);
  const [aggregatedData, setAggregatedData] = useState(null);
  const { insights, loading: insightsLoading, generateInsights } = useInsights(selectedReport?.id);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const patientData = await patientService.getPatient(id);
        setPatient(patientData);

        // Fetch all reports with parsed data for trends
        const reportsWithData = await reportService.getPatientReportsWithData(id);
        setAllReportsData(reportsWithData);
        
        // Also get basic reports list for the sidebar
        const reportsData = await reportService.getPatientReports(id);
        setReports(reportsData);

        if (reportsWithData.length > 0) {
          // Set the latest report as selected
          const latestReport = reportsWithData[reportsWithData.length - 1];
          setSelectedReport({
            id: latestReport.id,
            file_name: latestReport.file_name,
            created_at: latestReport.created_at
          });
          
          // Aggregate data from all reports for trends chart
          aggregateReportsData(reportsWithData);
        }
      } catch (error) {
        console.error('Failed to fetch data:', error);
      }
    };
    fetchData();
  }, [id]);

  const aggregateReportsData = (reportsWithData) => {
    // Aggregate biomarker data across all reports
    const aggregated = {};
    
    reportsWithData.forEach((report) => {
      if (report.parsed_data && report.parsed_data.data) {
        const reportDate = new Date(report.created_at).toLocaleDateString();
        const data = report.parsed_data.data;
        
        // For each biomarker, collect values from all reports
        Object.keys(data).forEach((biomarker) => {
          if (!aggregated[biomarker]) {
            aggregated[biomarker] = [];
          }
          
          const values = data[biomarker];
          if (Array.isArray(values) && values.length > 0) {
            const valueObj = values[0];
            aggregated[biomarker].push({
              value: valueObj.value || valueObj,
              unit: valueObj.unit,
              date: reportDate,
              reportId: report.id,
              raw_match: valueObj.raw_match
            });
          }
        });
      }
    });
    
    setAggregatedData(aggregated);
  };

  const handleGenerateInsights = async () => {
    if (selectedReport) {
      try {
        await generateInsights();
      } catch (error) {
        console.error('Failed to generate insights:', error);
      }
    }
  };

  return (
    <div className="min-h-screen bg-background p-4 md:p-8">
      <div className="max-w-7xl mx-auto">
        <button
          onClick={() => navigate('/dashboard')}
          className="flex items-center gap-2 text-muted-foreground hover:text-foreground mb-6"
        >
          <ArrowLeft className="w-4 h-4" />
          Back to Dashboard
        </button>

        {patient && (
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-foreground mb-2">
              {patient.first_name} {patient.last_name}
            </h1>
            <p className="text-muted-foreground">Patient ID: {patient.patient_id}</p>
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-2 space-y-6">
            {aggregatedData && Object.keys(aggregatedData).length > 0 && (
              <div className="bg-card border border-border rounded-lg p-6">
                <h2 className="text-xl font-semibold mb-4 text-foreground">Lab Trends Over Time</h2>
                <LabTrendsChart data={aggregatedData} />
              </div>
            )}

            <div className="bg-card border border-border rounded-lg p-6">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-xl font-semibold text-foreground">AI Insights</h2>
                <button
                  onClick={handleGenerateInsights}
                  disabled={insightsLoading || !selectedReport}
                  className="flex items-center gap-2 px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary/90 disabled:opacity-50"
                >
                  <Sparkles className="w-4 h-4" />
                  Generate Insights
                </button>
              </div>
              {insightsLoading ? (
                <p className="text-muted-foreground">Generating insights...</p>
              ) : insights.length === 0 ? (
                <p className="text-muted-foreground">No insights available. Generate insights to see AI-powered analysis.</p>
              ) : (
                <div>
                  {insights.map((insight) => (
                    <InsightCard key={insight.id} insight={insight} />
                  ))}
                </div>
              )}
            </div>
          </div>

          <div className="space-y-6">
            <div className="bg-card border border-border rounded-lg p-6">
              <h2 className="text-xl font-semibold mb-4 text-foreground">Reports</h2>
              <div className="space-y-2">
                {reports.map((report) => (
                  <div
                    key={report.id}
                    onClick={async () => {
                      setSelectedReport(report);
                      // Refresh insights when report changes
                      const fullReport = await reportService.getReportWithData(report.id);
                      // Insights will be refreshed automatically via useInsights hook
                    }}
                    className={`p-3 border rounded-lg cursor-pointer transition-colors ${
                      selectedReport?.id === report.id
                        ? 'border-primary bg-primary/5'
                        : 'border-border hover:border-primary'
                    }`}
                  >
                    <p className="font-medium text-foreground">{report.file_name}</p>
                    <p className="text-xs text-muted-foreground">
                      {new Date(report.created_at).toLocaleDateString()}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};


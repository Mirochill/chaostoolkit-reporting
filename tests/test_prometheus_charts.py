import chaosreport


class LineChart:
    instances = []

    def __init__(self, **kwargs):
        self.x_labels = []
        self.x_labels_major = []
        self.series = []
        self.title = None
        LineChart.instances.append(self)

    def add(self, label, values, allow_interruptions=False):
        self.series.append((label, values, allow_interruptions))

    def render(self, **kwargs):
        return b"<svg />"


def test_generate_chart_from_prometheus_formats_labels_in_utc(monkeypatch):
    LineChart.instances = []
    monkeypatch.setattr(chaosreport.pygal, "Line", LineChart)

    run = {
        "activity": {
            "provider": {
                "arguments": {"query": "up"},
            },
        },
        "output": {
            "data": {
                "resultType": "matrix",
                "result": [
                    {
                        "metric": {"pod": "frontend"},
                        "values": [
                            (0, "1"),
                            (3600, "2"),
                        ],
                    }
                ],
            },
        },
    }

    chaosreport.generate_chart_from_prometheus(run, "html")

    chart = LineChart.instances[0]
    assert chart.x_labels == [
        "1970-01-01\n 00:00:00",
        "1970-01-01\n 01:00:00",
    ]
    assert chart.x_labels_major == ["1970-01-01\n 00:00:00"]

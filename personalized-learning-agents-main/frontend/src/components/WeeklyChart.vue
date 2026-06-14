<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue'
import * as echarts from 'echarts'

const props = defineProps<{
  data: { day: string; hours: number }[]
  morningData?: number[]
  afternoonData?: number[]
  eveningData?: number[]
}>()

const chartRef = ref<HTMLDivElement>()
let chart: echarts.ECharts | null = null

const dayLabels = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']

function initChart() {
  if (!chartRef.value) return
  chart = echarts.init(chartRef.value)

  const hasStacked = props.morningData && props.afternoonData && props.eveningData

  const option: echarts.EChartsOption = {
    grid: {
      left: 48,
      right: 24,
      top: 32,
      bottom: 40,
    },
    legend: hasStacked ? {
      data: ['上午', '下午', '晚间'],
      bottom: 8,
      textStyle: {
        fontFamily: 'Inter, -apple-system, sans-serif',
        fontSize: 11,
        fontWeight: 500,
        color: '#7C5C3C',
      },
      itemWidth: 12,
      itemHeight: 12,
      itemGap: 20,
    } : undefined,
    xAxis: {
      type: 'category',
      data: hasStacked ? dayLabels : props.data.map(d => d.day),
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: {
        fontFamily: 'Inter, -apple-system, sans-serif',
        fontSize: 11,
        fontWeight: 500,
        color: '#948A80',
        margin: 12,
      },
    },
    yAxis: {
      type: 'value',
      name: hasStacked ? '' : 'h',
      nameTextStyle: {
        fontFamily: 'Inter, -apple-system, sans-serif',
        fontSize: 10,
        fontWeight: 500,
        color: '#948A80',
        padding: [0, 0, 0, 8],
      },
      splitLine: {
        lineStyle: {
          color: '#EFE6DC',
          type: 'solid',
          width: 1,
        },
      },
      axisLine: { show: false },
      axisTick: { show: false },
      axisLabel: {
        fontFamily: 'Inter, -apple-system, sans-serif',
        fontSize: 11,
        fontWeight: 500,
        color: '#948A80',
      },
      min: 0,
      max: hasStacked ? 6 : 8,
      interval: hasStacked ? 1 : 2,
    },
    series: hasStacked ? [
      {
        name: '上午',
        type: 'bar',
        stack: 'total',
        data: props.morningData!.map(v => ({
          value: v,
          itemStyle: {
            color: '#AECDD0',
            borderRadius: [4, 4, 0, 0],
          },
        })),
        barWidth: 28,
        emphasis: { focus: 'series' },
      },
      {
        name: '下午',
        type: 'bar',
        stack: 'total',
        data: props.afternoonData!.map(v => ({
          value: v,
          itemStyle: {
            color: '#F3B86B',
          },
        })),
        barWidth: 28,
        emphasis: { focus: 'series' },
      },
      {
        name: '晚间',
        type: 'bar',
        stack: 'total',
        data: props.eveningData!.map(v => ({
          value: v,
          itemStyle: {
            color: '#FCDDDA',
            borderRadius: [0, 0, 4, 4],
          },
        })),
        barWidth: 28,
        emphasis: { focus: 'series' },
      },
    ] : [
      {
        type: 'bar',
        data: props.data.map(d => ({
          value: d.hours,
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: d.hours > 5 ? '#FF9869' : d.hours > 3 ? '#F3B86B' : '#FEB797' },
              { offset: 1, color: d.hours > 5 ? '#E35749' : d.hours > 3 ? '#FF914D' : '#FF9869' },
            ]),
            borderRadius: [8, 8, 0, 0],
          },
        })),
        barWidth: 24,
        emphasis: {
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#E35749' },
              { offset: 1, color: '#C94030' },
            ]),
            borderRadius: [8, 8, 0, 0],
            shadowBlur: 12,
            shadowColor: 'rgba(227, 87, 73, 0.3)',
            shadowOffsetY: 4,
          },
        },
      },
    ],
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
      backgroundColor: '#FFFBF5',
      borderColor: '#EFE6DC',
      borderWidth: 1,
      borderRadius: 12,
      padding: [10, 14],
      textStyle: {
        fontFamily: 'Inter, -apple-system, sans-serif',
        fontSize: 12,
        fontWeight: 500,
        color: '#3A332E',
      },
      formatter: hasStacked
        ? undefined
        : (params: any) => {
            const p = Array.isArray(params) ? params[0] : params
            return `<span style="font-weight:700">${p.name}</span><br/><span style="color:#E35749">●</span> ${p.value} 小时`
          },
    },
  }

  chart.setOption(option)
}

function handleResize() {
  chart?.resize()
}

onMounted(() => {
  initChart()
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  chart?.dispose()
})

watch(() => [props.data, props.morningData, props.afternoonData, props.eveningData], () => {
  if (!chart) return
  initChart()
}, { deep: true })
</script>

<template>
  <div ref="chartRef" class="weekly-chart"></div>
</template>

<style scoped>
.weekly-chart {
  width: 100%;
  height: 100%;
  min-height: 240px;
}
</style>

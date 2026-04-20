import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router'

// Vant 组件库
import {
  Button,
  Cell,
  CellGroup,
  Field,
  Form,
  NavBar,
  Tabbar,
  TabbarItem,
  List,
  PullRefresh,
  Card,
  Tag,
  Icon,
  Toast,
  Dialog,
  ActionSheet,
  DatePicker,
  Popup,
  Picker,
  Uploader,
  Stepper,
  SwipeCell,
  Empty,
  Loading,
  Skeleton,
  Tabs,
  Tab,
  Search,
  Cascader,
  Area,
  PasswordInput,
  NumberKeyboard,
  CountDown,
  Divider,
  Grid,
  GridItem,
  Image,
  Col,
  Row,
  Notify,
  Swipe,
  SwipeItem,
  Lazyload,
} from 'vant'

// Vant 样式
import 'vant/lib/index.css'

// 全局样式
import './assets/styles/main.scss'

const app = createApp(App)

// 注册 Vant 组件
const vantComponents = [
  Button,
  Cell,
  CellGroup,
  Field,
  Form,
  NavBar,
  Tabbar,
  TabbarItem,
  List,
  PullRefresh,
  Card,
  Tag,
  Icon,
  Toast,
  Dialog,
  ActionSheet,
  DatePicker,
  Popup,
  Picker,
  Uploader,
  Stepper,
  SwipeCell,
  Empty,
  Loading,
  Skeleton,
  Tabs,
  Tab,
  Search,
  Cascader,
  Area,
  PasswordInput,
  NumberKeyboard,
  CountDown,
  Divider,
  Grid,
  GridItem,
  Image,
  Col,
  Row,
  Notify,
  Swipe,
  SwipeItem,
  Lazyload,
]

vantComponents.forEach((component) => {
  app.use(component)
})

app.use(createPinia())
app.use(router)

app.mount('#app')

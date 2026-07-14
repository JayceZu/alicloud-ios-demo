/**
 * Extra Jest mocks for homepage card UI tests (RN 0.44).
 */
const mockComponent = require('react-native/jest/mockComponent');

jest.mock('TouchableOpacity', () => mockComponent('TouchableOpacity'));
jest.mock('StatusBar', () => mockComponent('StatusBar'));
jest.mock('ScrollView', () => mockComponent('ScrollView'));

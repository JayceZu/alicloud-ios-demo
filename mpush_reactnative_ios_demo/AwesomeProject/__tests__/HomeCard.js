import 'react-native';
import React from 'react';
import HomeCard, { cardStyles } from '../components/HomeCard';

// Note: test renderer must be required after react-native.
import renderer from 'react-test-renderer';

it('renders HomeCard correctly', () => {
  const tree = renderer.create(
    <HomeCard
      title="设备标识"
      description="查看 DeviceId"
      accentColor="#1473E6"
    />
  );
  expect(tree).toBeTruthy();
});

it('exposes rounded card chrome styles', () => {
  expect(cardStyles.card.borderRadius).toBeGreaterThanOrEqual(12);
  expect(cardStyles.card.marginBottom).toBe(14);
  expect(cardStyles.cardBody.paddingHorizontal).toBe(18);
  expect(cardStyles.cardBody.paddingVertical).toBe(16);
});
